"""Exact numerical margins for the agreement-23 determinant with distinct Taylor pairs."""

from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def log_bounds(x):
    """Bounds for ln(x) by the odd-power series."""
    x = Q(x)
    a = (x - 1) / (x + 1)
    assert abs(a) < 1
    n = 48
    center = 2 * sum(a**j / j for j in range(1, 2 * n, 2))
    error = 2 * abs(a) ** (2 * n + 1) / (1 - a * a)
    return center - error, center + error


log2_lo, log2_hi = log_bounds(2)


def entropy_integral_upper(z):
    a = 1 - z
    numerator = (
        5 * (a**3 + z**3) / 36
        + Q(1, 9)
        - a / 4
        - (a**3 * log_bounds(a)[0] + z**3 * log_bounds(z)[0]) / 6
    )
    return numerator / log2_lo


J = 10**7
omega = 4 * 10**6
N = J * omega
mu, kappa = Q(2, 3), Q(2, 5)
f = kappa * kappa / 8
U = 1 + mu**2 + 2 * f
L = U * J / 4 + 11
v = J * kappa / 4
d = 4 * L - 2
delta = 2 * d + 1
eps, t = Q("0.0021"), Q("0.26")
assert Q(100, 41) ** 1000 < 2 ** (40 * 39)
assert 6 * (Q(39, 2) + 3) + 8 < 4 * 39
assert ((omega + t + Q(8, 39)) / 1000 + 4 * 1001 + 2 * t + Q(8, 39)) < eps * omega
assert U * J + 10 <= 4 * (L - 1) - 5
assert d < Q("1.485") * J and delta / N < Q("0.00000075")
assert (L + v) / J < Q("0.472")
assert (9 * 39 + 30) * (J + 4) + 5 * 39 * J + 200 < 20 * J * 39
assert 70 * v + 12 * 2 * J + 100 < 20 * J * 39

# Couple the two truncated profiles to a full one.
pairs = [(1, 5), (2, 4), (4, 2), (5, 1), None, None, None, (0, 3), (3, 0)]
for j in range(2):
    assert sorted(pair[j] for pair in pairs if pair) == list(range(6))
assert sorted(
    b + (sum(pair) + 1 if pair else 0) - 4 for b, pair in enumerate(pairs)
) == list(range(9))
assert kappa / 4 == Q(1, 10)

# Finite-place gain from alternating each target list.
beta = mu - mu * mu / 2 - f
loss = (
    (2 * L + eps * (L + v) + 4 * v) * (1 + Q(1, N)) / J
    - U / 2
    - 4 * v / J
    + delta / (2 * N)
    + (8 * J + 16 * t * v) / N
)
assert 0 < loss < Q("0.00101")
assert beta - Q("0.00101") > kappa
Tlo = (kappa - Q(1, N)) ** 2 / 8
assert Tlo > f - Q("1e-12")
extra = 0
for s in (mu, Q(1)):
    assert f / s <= Q("0.03")
    assert f / (s * J) + Q(2, N) < Q("4e-9")
    extra += f * f / (2 * s) - f**3 / (6 * s**3) - (Q("1e-12") + Q("4e-9")) * f / s
assert extra * (1 - Q(4, omega)) > f * Q("0.02470")
lower = Tlo / 2 * (beta - Q("0.00101") - 2 * kappa / 3) + f * Q("0.02470") / 2
assert all(isinstance(value, Q) for value in (Tlo, extra, lower))
assert lower > Q("0.0018146")

# Real determinant.
assert 4 * (N + delta) < 2**48
assert Q(26) * delta / N < Q("0.000020")
assert Q(2, J) + Q(1, N) < Q("0.000001")
row_ratio = d * (N + delta + 1) / (2 * J * N)
assert row_ratio < U / 2 + Q("0.000004")
assert row_ratio * 20 * J / N < Q("0.0000038")
assert Q("0.000004") + 3 * Q("0.000001") + Q(10, N) < Q("0.00001")
assert Q("0.000020") * row_ratio + Q("0.00001") + Q("0.000006") + Q("1e-7") < Q(
    "0.00004"
)
arch = (
    entropy_integral_upper(mu) / 2
    + mu**2 / 4
    - mu**3 / 6
    + entropy_integral_upper(kappa) / 8
    + Q("2.5") * f * (Q(1, 2) - kappa / 3)
    - (U - 1) / (8 * log2_hi)
)
assert arch < Q("0.070546")
gap = 39 * (Q("0.0018146") - Q("0.0000038")) - Q("0.070586")
assert gap > Q("0.000035")
print("Verified B < 2^39 for ell/h >= 2,000,000.")
print("Final margin exceeds 0.000035.")
