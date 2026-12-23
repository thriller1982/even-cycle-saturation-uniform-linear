"""Finite exact cross-checks; the all-q theorem is proved in paper.pdf."""
import argparse

if not __debug__:
    raise RuntimeError("Run with assertions enabled (omit -O).")


def seed(q):
    if q < 8 or q % 2:
        raise ValueError("q must be even and at least 8")
    n = q // 2 + 2
    if q % 4 == 0:
        widths = [2] * n
        matching = {1, n - 3}
        support_levels = (0, n - 1)
    else:
        widths = [1] + [2] * (n - 1) + [1]
        matching = {0, 2, len(widths) - 3}
        support_levels = (0, 3)
    levels, side, adj = [], [], []
    for i, size in enumerate(widths):
        levels.append(list(range(len(side), len(side) + size)))
        side.extend([i % 2] * size)
        adj.extend([0] * size)
    for i, (left, right) in enumerate(zip(levels, levels[1:])):
        for j, x in enumerate(left):
            for k, y in enumerate(right):
                if i not in matching or j == k:
                    adj[x] |= 1 << y
                    adj[y] |= 1 << x
    assert side.count(0) == side.count(1) == n
    assert sum(x.bit_count() for x in adj) == 2 * (2 * q - (q % 4 == 2))
    return adj, side, tuple(levels[i][0] for i in support_levels)


def endpoints(adj, start, length):
    """Enumerate all simple paths with a fixed start and exact edge count."""
    end = 0

    def visit(x, seen, left):
        nonlocal end
        choices = adj[x] & ~seen
        if left == 1:
            end |= choices
            return
        while choices:
            bit = choices & -choices
            choices ^= bit
            visit(bit.bit_length() - 1, seen | bit, left - 1)

    visit(start, 1 << start, length)
    return end


def check(q, add_a=0, add_b=0):
    adj, side, (s_a, s_b) = seed(q)
    masks = [sum(1 << x for x, d in enumerate(side) if d == j) for j in (0, 1)]
    for s in s_a, s_b:
        assert endpoints(adj, s, q - 2) == masks[side[s]] ^ (1 << s), (q, s)
    assert endpoints(adj, s_a, q - 3) & (1 << s_b), q
    for extra, support, s in ((add_a, s_b, 0), (add_b, s_a, 1)):
        for _ in range(extra):
            adj[support] |= 1 << len(adj)
            adj.append(1 << support)
            masks[s] |= 1 << len(side)
            side.append(s)
    for x, d in enumerate(side):
        if d == 0:
            found = endpoints(adj, x, q - 1)
            assert found == masks[1] ^ adj[x], (q, x, found ^ (masks[1] ^ adj[x]))
    print(f"q={q:2d}  parts={side.count(0)},{side.count(1)}  "
          f"edges={sum(x.bit_count() for x in adj)//2}  all checks pass", flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("q", type=int, nargs="*", default=list(range(8, 24, 2)))
    p.add_argument("--add-a", type=int, default=0)
    p.add_argument("--add-b", type=int, default=0)
    args = p.parse_args()
    if args.add_a < 0 or args.add_b < 0:
        p.error("leaf counts must be nonnegative")
    for x in args.q:
        check(x, args.add_a, args.add_b)
