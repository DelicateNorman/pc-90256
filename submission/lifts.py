"""Check the stated lifts on all ordered dominance intervals through size ten."""

from functools import cache
from itertools import accumulate
from collections import Counter


@cache
def parts(n, cap):
    if not n:
        return ((),)
    return tuple((k,) + p for k in range(1, min(n, cap) + 1) for p in parts(n - k, k))


def trim(t):
    return tuple(i for i in t if i)


def sort(t):
    return tuple(sorted(trim(t), reverse=True))


def dom(s, t):
    return all(
        a >= b
        for a, b in zip(accumulate(s + (0,) * len(t)), accumulate(t + (0,) * len(s)))
    ) and sum(s) == sum(t)


@cache
def transpose(t):
    return tuple(sum(c >= j for c in t) for j in range(1, max(t, default=0) + 1))


@cache
def theta(t):
    return sum(t) * (sum(t) - 1) // 2 - sum(
        j - i for i, w in enumerate(t) for j in range(w)
    )


def fit(t, u):
    return all(i >= j for i, j in zip(t + (0,) * len(u), u))


def skew(t, u):
    assert fit(t, u)
    return tuple(i - j for i, j in zip(t, u + (0,) * len(t)))


def data(t, u):
    r = skew(t, u)
    b = sum(r)
    a = sum(u)
    z = sum(x == y for x, y in zip(t, u))
    e = sum(r[len(u) :])
    dot = sum(x * y for x, y in zip(r, u))
    inv = sum(max(0, r[j] - r[i]) for j in range(len(t)) for i in range(j))
    d = theta(t) - theta(u)
    h = d - theta(sort(r))
    assert h == a * b - dot + inv
    return z, e, dot, d, h


def chain(t, s):
    while t != s:
        i = next(i for i, (x, y) in enumerate(zip(s, t)) if x != y)
        j = next(j for j in range(i + 1, len(t)) if t[j] > (s[j] if j < len(s) else 0))
        while j + 1 < len(t) and t[j] == t[j + 1]:
            j += 1
        w = list(t)
        w[i] += 1
        w[j] -= 1
        v = trim(w)
        assert sort(v) == v and dom(s, v)
        yield i, j, v
        t = v


def rowlift(t, u, s):
    a = sum(u)
    b = sum(t) - a
    z, e, x, d, h = data(t, u)
    large = 2 * e > b
    for i, j, next_t in chain(t, s):
        r = skew(t, u)
        w = list(u)
        if r[j] == 0 or (large and j < len(u) and r[j] == 1 and r[i] > 0):
            w[i] += 1
            w[j] -= 1
        v = sort(w)
        assert dom(v, u)
        zz, ee, xx, dd, hh = data(next_t, v)
        assert xx >= x and (zz <= z if large else ee <= e)
        assert 2 * dd <= 3 * d and 2 * hh <= 3 * h
        t, u = next_t, v
    return u


def collift(t, u, s):
    upper = list(transpose(s))
    lower = transpose(t)
    levels = skew(lower, transpose(u))
    for f in range(1, max(levels) + 1):
        indices = [i for i, height in enumerate(levels) if height >= f]
        mult = Counter(upper[i] for i in indices)
        for i in reversed(range(len(upper))):
            h = upper[i]
            if mult[h]:
                assert h > 0
                mult[h] -= 1
                upper[i] -= 1
        assert sort(upper) == trim(upper)
    return transpose(tuple(upper))


def rightmost(t, u):
    return transpose(sort(skew(transpose(t), transpose(u))))


def test():
    runs = Counter()
    for n in range(2, 11):
        ps = parts(n, n)
        for t in ps:
            for a in range(1, n):
                for u in parts(a, a):
                    if not fit(t, u):
                        continue
                    z, e, x, d, h = data(t, u)
                    for s in ps:
                        if not dom(s, t) or s == t:
                            continue
                        w = rowlift(t, u, s)
                        v = collift(t, u, s)
                        assert dom(w, u) and dom(v, u)
                        assert 2 * (theta(s) - theta(v)) <= 3 * d
                        assert dom(rightmost(s, v), rightmost(t, u))
                        runs[2 * e > n - a] += 1
                        if h > 0 and 2 * data(s, w)[4] == 3 * h:
                            runs["sharp"] += 1
    print(
        "Strict dominance / inner cases, small and large exterior:",
        runs[False],
        runs[True],
        "sharp positive cross cases",
        runs["sharp"],
    )


if __name__ == "__main__":
    test()
