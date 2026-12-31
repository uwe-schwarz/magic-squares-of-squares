"""Numerical margins and reversal identities for the side estimate."""

from fractions import Fraction as Q
from itertools import product

from agreement_23_large import (
    e_lo,
    entropy_integral_upper,
    ln_unit_hi,
    log2_hi,
    log2_lo,
    log_bounds,
)

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

# Reversal identity after clearing s^2, tested on more points than
# the degrees in X and s. The sign of G is then fixed by the chart.
for X, s in product(map(Q, range(1, 10)), repeat=2):
    R = X * X - 1

    def J_at(u, R=R, X=X):
        return R * (1 - u * u / (X * X)) + 6 * u

    assert s * s * J_at(-X * X / s) == -X * X * J_at(s)
    assert (1 / (X * X) - 1) * X * X == -R

J = 10**7
omega = 2 * 10**7
N = J * omega
t0, t1 = Q(8, 47), Q("0.261")
eps = Q("0.001")
assert Q("0.41") * 256**4 > 2**30
assert Q(100, 41) ** 1000 < 2**1320
assert ((omega + t1 + Q(8, 30)) / 2000 + 4 * 2001 + 2 * t1 + Q(8, 30)) / omega < eps
c0, c1 = Q("0.17"), Q("0.262")
assert c0 < t0 / (1 + eps) < t1 / (1 - eps) < c1
k = Q(4, 11)
assert 11 * k == 4 and 4 * c1 < 2
# At each reversed diagonal place the unnormalized G has order -2.
# Allow one basis factor and one factor per Euler multiplier.
assert c1 * k < Q(1, 10)
assert 2 * J + 2 * (c1 * k * J + 1) < 6 * J
for j in (0, 1, J - 1, J, J + 1):
    remaining = j * (omega - 2) + max(0, N - j * omega)
    assert remaining >= N - 2 * J
U = 1 + c1 * (2 + k * k)
d = J * U + 44
extra = 2 * d + 1
assert d < Q("1.56") * J and extra / N < Q("0.0000002")
assert (2 + eps) * (
    Q(22, J) + (U / 2 + 2 * c1 * k) / N + Q(22, J * N)
) + extra / N + 12 * J * (1 + 2 * t1) / N < Q("0.00005") * t0
error = eps * (1 - (2 + k * k) * c0) / (2 * t0) + 2 * eps * k / (1 - eps)
assert 0 < 1 - (2 + k * k) * c1 and error < Q("0.0027")
assert 2 - k * k - error - Q("0.00005") > Q("1.864")
assert Q("1.864") - 4 * k > 0 and 4 / (N * k) < Q("0.0001")
assert k * k / 2 * (Q("1.8639") - 8 * k / 3) > Q("0.0591")

assert Q(4, J) + Q(4, N) < Q("1e-6")
ratio = d * (N + extra + 1) / (J * N)
assert ratio < U + Q("0.000005")
assert 4 * (N + extra) < 2**50
assert 50 * extra / N < Q("0.000008")
assert Q("1.56") * 20 * J * 47 / N < Q("0.000074")
assert Q("0.000074") + Q("0.00001") * ratio + Q("0.000012") + Q("0.000011") < Q(
    "0.00015"
)
cost = (
    Q(1, 3)
    + entropy_integral_upper(k)
    + 3 * k * k * (Q(1, 2) - k / 3)
    - k * k / (4 * log2_hi)
)
assert cost < Q("0.46766") and cost + Q("0.00015") / c0 < Q("0.469")
assert 8 * Q("0.0591") > Q("0.469")

assert 7 * log2_hi + 30000001 * 480 * log2_hi < e_lo**24
assert max(8 * log2_hi + ln_unit_hi, 2 * log_bounds(7)[1] + 2 * ln_unit_hi) < Q("7.43")
assert Q("7.43") + 51 * log2_hi < 43 and (47 * log2_hi + ln_unit_hi) / 2 < Q("17.2")
bound = Q("1.002") * 6 * 10**16 * 256 / (8 * log2_lo) * 43 * Q("17.2") * Q("0.89")
assert bound < 185 * 10**19 < e_lo**53 / (53 + log_bounds(5)[1])
print("Side estimate A < 256 and uniform log log x < 53 margins passed.")
