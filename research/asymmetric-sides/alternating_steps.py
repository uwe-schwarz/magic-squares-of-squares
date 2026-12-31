"""Exact rational arithmetic for the determinant estimates in alternating-steps.md."""

from fractions import Fraction as Q
from itertools import pairwise


def check(ok):
    if not ok:
        raise ArithmeticError("failed estimate")


def log_bounds(q):
    """Bound ln(q) from the geometric series for the integral, q > 1."""
    check(q > 1)
    x = (q - 1) / (q + 1)
    t = 30
    value = sum(2 * x ** (2 * i + 1) / (2 * i + 1) for i in range(t))
    return value, value + 2 * x ** (2 * t + 1) / ((2 * t + 1) * (1 - x * x))


ll, ul = log_bounds(Q(2))
D0, J = 9_999_999, 10_000_000
d0 = Q("2.097")
n0 = Q("1.048")
eta = Q(1, 34 * D0)


def common_checks():
    # The discriminant triple works already at the stated small degrees.
    for j, exponent in ((22, 27), (1000, 25)):
        check((416 * 240 * (j + 1) * 5632**j) ** 2 < 2 ** (exponent * j))
        check((5632 * (j + 2)) ** 2 < (j + 1) ** 2 * 2**exponent)
    check((416 * 240 * 301 * 5632**300) ** 5 < 2 ** (63 * 300))
    check((5632 * 302) ** 5 < 301**5 * 2**63)
    k = Q(".44")
    f = k * k / 4
    check(2 * (1 + f) + Q(72, D0) < d0)
    check(Q("1.62") + Q(3, D0) < Q("1.621"))
    check(1 + Q("1.621") / 34 < n0)
    check(d0 * n0 / 2 < Q("1.3"))
    # Independence, using 2 sqrt(2) > 2.825.
    check(Q("2.825") ** 2 < 8)
    check(Q("1.175") * (D0 + 2) + k * D0 + 4 < Q("1.62") * D0)
    # Alternating determinant and boundary of the target triangle.
    check(Q(1, D0) + 2 * eta + eta / D0 + eta < Q(".0000005"))
    check(((k + Q(4, D0) + eta) ** 2 - (k - eta) ** 2) / 8 < Q(".0000001"))
    # Underlying rows and coordinate rows.
    check(Q(2 * (3 * 6 + 37), 128) + Q(36, 128**2) < Q(7, 8))
    check(d0 * J < 2**26)
    check((1 + f) * J / 4 + 11 + k * J / 2 < 4_900_000)
    check(91 * 4_900_000 < 2**29)
    check(6 * 4_900_000 + 29 * 1_100_000 + 13 < 62_000_000)
    check(f + k * eta / 2 + Q(4, D0) < Q(".049"))
    check(Q(".049") * 62_000_000 / D0 < Q(".31"))
    check(d0 * (Q(".81") + Q(1, D0)) * n0 / 2 < Q(".90"))
    # Entropy and rounding.
    check(log_bounds(Q(24))[1] / (2 * ll) < Q("2.293"))
    check(1 / (4 * ll) + k * k / 8 + Q(1, 4) + Q("2.293") * k * k / 8 < Q(".691"))
    check(1 / (2 * ul) > Q(".72"))
    check(n0 * Q("1.647") < 2)
    check(n0 / eta < 2**30)
    check((16 + 25 * n0) / D0 + (100 + 2 * 30) * eta < Q(".000008"))


def amounts(R, H, m):
    """Upper bounds for a/H and (Q-P)/(rho H) in section 1."""
    C = Q(25, 2) if R >= 3000 else Q(63, 5) if R >= 900 else Q(27, 2)
    a = (Q(2 * R, 3) + 3 + C * (Q(R, 3) + 1) / H) / (R - 2)
    eps = a / m + (3 * (1 + Q(1, m)) / H + (m + 1) * (1 + Q(7, H))) / R
    return a, eps


def estimate(R, H, K, m):
    """Check all four corners for a single height and slope threshold."""
    check(R >= 68 and H >= 25 and 300 <= K <= 440 and m >= 1)
    k = Q(K, 1000)
    f = k * k / 4
    a, eps = amounts(R, H, m)
    r0 = (1 - a) / (a + eps)
    check(Q(1, 2) < a < 1 and 0 < r0 < 1)
    z = 1 - k
    h = (
        5 * (k**3 + z**3) / 36
        + Q(1, 9)
        - z / 4
        + (k**3 * log_bounds(1 / k)[1] + z**3 * log_bounds(1 / z)[1]) / 6
    )
    cost = (
        Q(1, 12)
        - f / (4 * ul)
        + h / (4 * ll)
        + Q("2.293") / 2 * (k**2 / 4 - k**3 / 6)
        + Q(".000008")
    )
    cost += ((H + 9) * 2 + (2 * H + 45) * Q("1.3")) * eta
    y = k - eta
    c = f / 2 - Q(".0000005")
    check(0 < c * (1 + 1 / r0) < 1)
    extra = c * c * (1 - c * (1 + 1 / r0) / 3)
    check(0 < extra < c * c < ((1 + f) / 2 + Q(18, D0)) * y * y / 8 + y**3 / 48)
    margins = []
    for r in (r0, Q(1)):
        for t in (Q(0), Q(1, R)):
            S, delta = t * (1 + r), (1 - r) * eps
            A = Q(3, 2) - ((1 + f) / 2 + Q(18, D0)) * (2 + delta + S) - Q(".811") * S
            B = 1 + (delta + S) / 2
            check(A - B * (k + Q(4, D0) + eta) > -1)
            gain = A * y * y / 8 - (1 + B) * y**3 / 24
            gain += S / (8 * (1 + Q("1.621") * S)) - S / (2 * D0)
            gain += extra * (2 + delta) - Q(".0000001")
            margin = (
                H * gain
                - cost
                - (H + 9) * t * (1 + r * r) / (3 * (1 + r))
                - Q("1.21") * S
            )
            check(margin > Q(".00001"))
            margins.append(margin)
    return min(margins)


STEPS = [
    (68, 435, 370, 7),
    (70, 360, 370, 7),
    (80, 200, 375, 8),
    (90, 150, 380, 8),
    (95, 120, 380, 8),
    (105, 100, 385, 9),
    (112, 90, 385, 9),
    (125, 78, 385, 9),
    (140, 70, 390, 10),
    (150, 65, 390, 10),
    (165, 60, 395, 11),
    (180, 55, 395, 11),
    (210, 50, 400, 12),
    (225, 48, 400, 12),
    (250, 45, 400, 13),
    (290, 42, 405, 14),
    (325, 40, 405, 15),
    (345, 39, 405, 15),
    (370, 38, 405, 16),
    (400, 37, 410, 16),
    (435, 36, 410, 17),
    (480, 35, 410, 18),
    (535, 34, 410, 19),
    (605, 33, 415, 20),
    (700, 32, 415, 22),
    (825, 31, 415, 23),
    (975, 30, 420, 25),
    (1250, 29, 420, 29),
    (1700, 28, 425, 33),
    (2600, 27, 425, 41),
    (4700, 26, 430, 55),
    (14000, 25, 435, 95),
]


def height():
    """Combine consecutive thresholds with the finite lower bound."""
    check(STEPS[0][:2] == (68, 435))
    for (R, H, _, m), (T, stop, *_) in pairwise(STEPS):
        check(R < T and H > stop >= 31)
        a, eps = amounts(R, 31, m)
        check(0 < a < 1 and (a + eps) / (1 - a) < min(11, Q(4100, T)))
        H = min(H, 78)
        a, eps = amounts(R, H, m)
        check(H * (1 + T * (2 * a + eps)) < 2 * 22550)
        if stop == 31:
            check(T == 825 and 2**22550 < 10**6800)
            print("combined height and both slopes verified")
            return
    raise ArithmeticError("missing final threshold")


if __name__ == "__main__":
    common_checks()
    for step in STEPS:
        gap = estimate(*step)
        print(*step, "margin times 10^6 exceeds", int(10**6 * gap))
    height()
