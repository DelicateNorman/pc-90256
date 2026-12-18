"""Independent LR support via the lattice word rule. No lifting routine used."""

from itertools import accumulate
from functools import cache
from collections import Counter


@cache
def parts(n):
    if n == 0:
        return [()]
    return [
        (x,) + v for x in range(1, n + 1) for v in parts(n - x) if not v or x >= v[0]
    ]


def ge(x, y):
    a = list(accumulate(x))
    b = list(accumulate(y))
    return len(a) <= len(b) and all(i >= j for i, j in zip(a, b))


def cols(t):
    return tuple(sum(x >= i for x in t) for i in range(1, max(t, default=0) + 1))


def sub(t, u):
    return tuple(v - (u[i] if i < len(u) else 0) for i, v in enumerate(t))


def decreasing(r):
    return tuple(sorted((x for x in r if x), reverse=True))


@cache
def A(t):
    n = sum(t)
    return (
        n * (n - 1) // 2
        - sum(x * (x - 1) // 2 for x in t)
        + sum(x * (x - 1) // 2 for x in cols(t))
    )


@cache
def support(t, u):
    cells = [
        (i, j)
        for i, r in enumerate(sub(t, u))
        for j in range(t[i] - 1, t[i] - r - 1, -1)
    ]
    contents = set()
    tab = {}

    def add(i, v):
        if i == len(cells):
            contents.add(v)
            return
        x, y = cells[i]
        for a in range(
            tab.get((x - 1, y), -1) + 1, min(tab.get((x, y + 1), len(v)), len(v)) + 1
        ):
            w = list(v) + [0]
            if a and w[a] == w[a - 1]:
                continue
            w[a] += 1
            tab[x, y] = a
            add(i + 1, tuple(w if w[-1] else w[:-1]))
            del tab[x, y]

    add(0, ())
    return contents


def constituents(n, t, a):
    d = {}
    for u in parts(a):
        if len(u) > len(t) or min(sub(t, u)) < 0:
            continue
        actual = support(t, u)
        low = decreasing(sub(t, u))
        high = cols(decreasing(sub(cols(t), cols(u))))
        assert low in actual and high in actual
        assert all(ge(v, low) and ge(high, v) for v in actual)
        d[u] = actual
    return d


def extra(t, u, vs, w, v):
    return min(w * (A(t) - A(u) - A(z)) + v * A(z) for z in vs)


cnt = Counter()
for n in range(2, 10):
    for a in range(1, n):
        table = {t: constituents(n, t, a) for t in parts(n)}
        for t, items in table.items():
            for u, vs in items.items():
                cnt["skew"] += 1
                assert len(vs)
                cnt["supports"] += len(vs)
                for s, new in table.items():
                    if not ge(s, t) or s == t:
                        continue
                    cand = [(z, S) for z, S in new.items() if ge(z, u)]
                    for w, v in [(1, 0), (3, 2), (1, 1), (2, 3), (0, 1)]:
                        x = extra(t, u, vs, w, v)
                        y = min(extra(s, z, S, w, v) for z, S in cand)
                        assert 0 <= 2 * y <= 3 * x
                        cnt["rates"] += 1
                        cnt["unit_fail"] += int(y > x)
                        cnt["strict_below_sharp_fail"] += int(y > 0 and 2 * y == 3 * x)
assert cnt["unit_fail"] and cnt["strict_below_sharp_fail"]
print(dict(cnt))
