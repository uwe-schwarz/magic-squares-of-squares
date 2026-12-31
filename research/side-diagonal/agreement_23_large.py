"""Exact numerical margins for the agreement-23 determinant."""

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
tmax = Q("0.257")
r = Q("0.425")
f = r * r / 8
eps = Q("0.0021")
assert 7**5 > 2**14 and (Q(100, 41)) ** 1000 < 2**1316
assert 6 * (Q(47, 2) + 3) + 8 < 4 * 47

# Height recurrence and parameter rounding at the smallest sizes.
steps = 1000
assert (
    (omega + tmax + Q(8, 47)) / steps + 4 * (steps + 1) + 2 * tmax + Q(8, 47)
) < eps * omega
assert (1 - eps) * omega / (2 * tmax) > 4
Lmax = (1 + f) * J / 2 + 11
dmax = 4 * Lmax - 2
assert dmax < Q("2.046") * J and Lmax + 2 + 3 * J * r / 4 < 2 * J
assert (2 + r * r / 4) * J + 10 < 4 * (Lmax - 1) - 5
extra = 2 * dmax + 1
assert extra / N < Q("0.0000011")
assert (Lmax + J * r / 4) / J < Q("0.618")

# Finite determinant losses.
v = J * r / 4
loss = (
    (2 * Lmax + eps * (Lmax + v) + 4 * v) * (1 + Q(1, N)) / J
    - (1 + f)
    - 4 * v / J
    + extra / (2 * N)
    + (8 * J + 16 * tmax * v) / N
)
assert 0 < loss < Q("0.5") - f - Q("0.476")
assert Q("0.476") - r > 0
assert 2 / (N * r) < Q("0.00001")
assert f / 2 * (Q("0.47599") - 2 * r / 3) > Q("0.002174")

# Clearing and real row bounds.
assert (9 * 47 + 30) * (J + 4) + 5 * 47 * J + 200 < 20 * J * 47
assert (70 * v + 12 * 2 * J + 100) < 20 * J * 47
assert 4 * (N + extra) < 2**48
assert 51 * extra / N < Q("0.00006")
assert Q(1, J) + Q(1, N) < Q("0.000001")
row_ratio = dmax * (N + extra + 1) / (2 * J * N)
assert row_ratio < 1 + f + Q("0.000004")
assert row_ratio * 20 * J / N < Q("0.000006")
assert Q("0.000004") + 3 * Q("0.000001") + Q(10, N) < Q("0.00001")
assert Q("0.00006") * row_ratio + Q("0.00001") + Q("0.000006") + Q("1e-7") < Q("0.0002")
real = (
    Q(1, 12)
    - f / (4 * log2_hi)
    + entropy_integral_upper(r) / 8
    + Q("2.5") * f * (Q(1, 2) - r / 3)
    + Q("0.0002")
)
assert real < Q("0.10156")
gap = 47 * Q("0.002168") - Q("0.10156")
assert gap > Q("0.00033")
print("Verified B < 2^47 for ell/h >= 2,000,000.")
print("Final margin exceeds 0.00033.")


def convolution(a, b, n):
    return [sum(a[i] * b[j - i] for i in range(j + 1)) for j in range(n)]


def series_root(coefficients, initial, n):
    a = [initial]
    assert initial**2 == coefficients[0]
    for j in range(1, n):
        a.append(
            (coefficients[j] - sum(a[i] * a[j - i] for i in range(1, j)))
            / (2 * initial)
        )
    assert convolution(a, a, n) == coefficients[:n]
    return a


def test_pole(m, initial, n=16):
    # Reciprocal arithmetic chart, with m = 1/X and R' = m^2-1.
    R = m * m - 1
    C = m * m + 1
    J = [R, 6, -R / (m * m)] + [0] * (n - 3)
    G2 = convolution(J, J, n)
    G2[2] -= 4
    G = series_root(G2, -R, n)
    E = series_root([C, -4, C / (m * m)] + [0] * (n - 3), initial, n)
    GE = convolution(G, E, n)
    for L in (4, 17):
        V = [Q((-1) ** i * (i + 3)) for i in range(n)]
        for j in range(6):
            size = len(V)
            degree = L + j
            # Apply the original operator to s^degree V(1/s).
            d = [(degree - i) * v for i, v in enumerate(V)]
            raw = [
                -z - degree * R * w
                for z, w in zip(convolution(GE, d, size), convolution(E, V, size))
            ]
            assert raw[0] == 0
            # Independently apply the framed formula of Section 5.
            derivative = [(i + 1) * v for i, v in enumerate(V[1:])]
            h = [
                z - degree * w
                for z, w in zip(
                    convolution(G, derivative, size - 1),
                    convolution(G[1:], V, size - 1),
                )
            ]
            V = convolution(E, h, size - 1)
            assert raw[1:] == V


for m, initial in ((Q(3, 4), Q(5, 4)), (Q(4, 3), Q(5, 3))):
    test_pole(m, initial)
    test_pole(m, -initial)
print("Reciprocal pole tests passed.")

# Uniform height corollary at the actual B, using natural logs.
assert 2**9 < Q(41, 100) * 7**4 and 100 * 2**47 < 41 * 4400**4 and 7**5 > 4400
assert (Q(100, 41)) ** 100 < 2**144
t = Q("0.29")
assert ((omega + t + Q(8, 9)) / 1000 + 6 * 1001 + 2 * t + Q(8, 9)) / omega < Q("0.003")
eta = Q("0.997")
assert (1 + eta) / (2 * (eta - 2 * t / omega)) < Q("1.002")
e_lo = sum(Q(1, factorial) for factorial in (1, 1, 2, 6, 24, 120, 720, 5040))
assert 7 * log2_hi + (6000001) * 480 * log2_hi < 21 * 10**8 < e_lo**22
ln4400_lo, ln4400_hi = [
    u + 12 * v for u, v in zip(log_bounds(Q(4400, 4096)), (log2_lo, log2_hi))
]
assert Q(17, 12) ** 2 > 2
ln_unit_hi = log_bounds(Q(35, 6))[1]
assert ln4400_hi + 4 * ln_unit_hi + 51 * log2_hi < 52
assert (47 * log2_hi + ln_unit_hi) / 2 < 18 and ln_unit_hi / 2 < Q("0.89")
bound = Q("1.002") * 6 * 10**16 * 4400 / ln4400_lo * 52 * 18 * Q("0.89")
assert bound < 27 * 10**21 < e_lo**56 / (56 + log_bounds(5)[1])
print("Uniform log log x < 56 numerical margins passed.")
