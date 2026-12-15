import os
import sys


sys.setrecursionlimit(10000)


def max_clique(adj, n):
    if n == 0:
        return 0

    order0 = sorted(range(n), key=lambda v: -adj[v].bit_count())
    relabel = [0] * n
    for i, v in enumerate(order0):
        relabel[v] = i

    nbr = [0] * n
    for i, v in enumerate(order0):
        mask = 0
        bits = adj[v]
        while bits:
            bit = bits & -bits
            bits ^= bit
            mask |= 1 << relabel[bit.bit_length() - 1]
        nbr[i] = mask

    best = 0
    candidates = (1 << n) - 1
    while candidates:
        bits = candidates
        chosen = -1
        chosen_degree = -1
        while bits:
            bit = bits & -bits
            bits ^= bit
            v = bit.bit_length() - 1
            degree = (nbr[v] & candidates).bit_count()
            if degree > chosen_degree:
                chosen_degree = degree
                chosen = v
        best += 1
        candidates &= nbr[chosen]

    def expand(size, candidates):
        nonlocal best
        if not candidates:
            if size > best:
                best = size
            return
        if size + candidates.bit_count() <= best:
            return

        order = []
        bounds = []
        remaining = candidates
        color = 0
        while remaining:
            color += 1
            pool = remaining
            while pool:
                bit = pool & -pool
                v = bit.bit_length() - 1
                remaining ^= bit
                pool ^= bit
                pool &= ~nbr[v]
                order.append(v)
                bounds.append(color)

        for i in range(len(order) - 1, -1, -1):
            if size + bounds[i] <= best:
                return
            v = order[i]
            expand(size + 1, candidates & nbr[v])
            candidates &= ~(1 << v)

    expand(0, (1 << n) - 1)
    return best


def bipartite_matching(adj, left, n):
    match_left = [-1] * n
    seen = [0] * n
    stamp = 0

    def augment(u):
        bits = adj[u]
        while bits:
            bit = bits & -bits
            bits ^= bit
            v = bit.bit_length() - 1
            if seen[v] != stamp:
                seen[v] = stamp
                w = match_left[v]
                if w < 0 or augment(w):
                    match_left[v] = u
                    return True
        return False

    total = 0
    bits = left
    while bits:
        bit = bits & -bits
        bits ^= bit
        u = bit.bit_length() - 1
        stamp += 1
        if augment(u):
            total += 1
    return total


def solve(data):
    values = list(map(int, data.split()))
    pos = 0
    tests = values[pos]
    pos += 1
    answers = []

    for _ in range(tests):
        n = values[pos]
        m = values[pos + 1]
        pos += 2
        adj = [0] * n
        loops = 0
        for _ in range(m):
            u = values[pos]
            v = values[pos + 1]
            pos += 2
            if u == v:
                loops |= 1 << u
            else:
                adj[u] |= 1 << v
                adj[v] |= 1 << u

        answer = loops.bit_count()
        if loops:
            bits = loops
            while bits:
                bit = bits & -bits
                bits ^= bit
                adj[bit.bit_length() - 1] = 0
            for u in range(n):
                adj[u] &= ~loops

        seen_vertices = 0
        for start in range(n):
            if (seen_vertices >> start) & 1:
                continue

            color = [-1] * n
            color[start] = 0
            queue = [start]
            head = 0
            component = 0
            bipartite = True
            while head < len(queue):
                u = queue[head]
                head += 1
                component |= 1 << u
                cu = color[u]
                bits = adj[u]
                while bits:
                    bit = bits & -bits
                    bits ^= bit
                    v = bit.bit_length() - 1
                    cv = color[v]
                    if cv < 0:
                        color[v] = cu ^ 1
                        queue.append(v)
                    elif cv == cu:
                        bipartite = False

            seen_vertices |= component
            if bipartite:
                left = 0
                for u in queue:
                    if color[u] == 0:
                        left |= 1 << u
                answer += bipartite_matching(adj, left, n)
            else:
                vertices = []
                bits = component
                while bits:
                    bit = bits & -bits
                    bits ^= bit
                    vertices.append(bit.bit_length() - 1)
                k = len(vertices)
                index = [-1] * n
                for i, v in enumerate(vertices):
                    index[v] = i
                complement = [0] * k
                for i, v in enumerate(vertices):
                    mask = component & ~adj[v] & ~(1 << v)
                    local = 0
                    while mask:
                        bit = mask & -mask
                        mask ^= bit
                        local |= 1 << index[bit.bit_length() - 1]
                    complement[i] = local
                answer += k - max_clique(complement, k)

        answers.append(answer)

    return answers


def main():
    name = next(f for f in os.listdir('/input') if f.endswith('.in'))
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    answers = solve(data)
    with open('/output/' + name[:-3] + '.out', 'wb') as f:
        f.write(('\n'.join(map(str, answers)) + '\n').encode())


if __name__ == '__main__':
    main()
