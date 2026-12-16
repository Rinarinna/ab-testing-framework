"""Fixed-horizon binary experiments with one independent observation per user."""
from math import erfc, sqrt
from statistics import NormalDist

import numpy as np


def mde(p, n):
    if not 0 < p < 1 or n <= 0:
        raise ValueError('Invalid baseline or arm size')
    normal = NormalDist()
    return (normal.inv_cdf(.975) + normal.inv_cdf(.8))*sqrt(2*p*(1-p)/n)


def compare(a, n, b, m, seed=42):
    if any(type(x) is not int for x in (a, n, b, m)) or not (0 <= a <= n and 0 <= b <= m and n*m):
        raise ValueError('Expected integer success counts and positive totals')
    p, q = a/n, b/m
    pooled = (a+b)/(n+m)
    se = sqrt(pooled*(1-pooled)*(1/n+1/m))
    pvalue = erfc(abs(q-p)/(sqrt(2)*se)) if se else 1.
    srm = erfc(abs(n-m)/sqrt(2*(n+m)))
    rng = np.random.default_rng(seed)
    draws = rng.binomial(m, q, 10000)/m - rng.binomial(n, p, 10000)/n
    lo, hi = np.quantile(draws, [.025, .975])
    status = 'check allocation' if srm < .01 else ('reject' if pvalue < .05 else 'inconclusive')
    return dict(delta=q-p, control=p, treatment=q, ci_low=lo, ci_high=hi,
                p_value=pvalue, srm_p=srm, decision=status)


def run():
    cases = [('Equal rates', 500, 5000, 500, 5000), ('Higher rate', 500, 5000, 580, 5000),
             ('Imbalance', 550, 5500, 540, 4500)]
    return [dict(case=name, **compare(a, n, b, m), planned_mde=mde(.1, 5000))
            for name, a, n, b, m in cases]
