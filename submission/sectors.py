"""Optional matrix check. Pass the pinned exchange/verify.py file as argument."""

from importlib.util import spec_from_file_location, module_from_spec
from itertools import combinations
import sys
from lifts import parts, fit, skew, sort, rightmost, theta

spec = spec_from_file_location("previous", sys.argv[1])
v = module_from_spec(spec)
spec.loader.exec_module(v)
old = [(0, 1, 1), (0, 2, 1), (1, 2, 3)]
energies = {(3,): 0, (2, 1): 3, (1, 1, 1): 10}
for u, e in energies.items():
    assert v.compare(v.sector(u, old), e) == 0

tested = wrong = 0
for b in range(1, 5):
    for w, rate in ((1, 0), (3, 2), (2, 2), (1, 3), (0, 2)):
        n = 3 + b
        edges = (
            old
            + [(i, j, w) for i in range(3) for j in range(3, n)]
            + [(i, j, rate) for i, j in combinations(range(3, n), 2)]
        )
        for t in parts(n, n):

            def prediction(change):
                vals = []
                for u, e in energies.items():
                    if not fit(t, u):
                        continue
                    z = sort(skew(t, u)) if ((rate <= w) != change) else rightmost(t, u)
                    vals.append(e + w * (theta(t) - theta(u)) + (rate - w) * theta(z))
                return min(vals)

            h = v.sector(t, edges)
            assert v.compare(h, prediction(False)) == 0
            wrong += int(v.compare(h, prediction(True)) != 0)
            tested += 1
assert wrong > 0
print("Exact sector minima:", tested, "wrong extremum detected:", wrong)
