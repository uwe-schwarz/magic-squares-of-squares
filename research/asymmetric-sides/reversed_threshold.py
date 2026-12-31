"""Exact rational bounds for the minimum-slope threshold in reversed-threshold.md."""

from fractions import Fraction as Q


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


def main():
    H, J = 30, 10**7
    low_D, D, N = J - 1, J, 163_800_000_000
    k = Q(19, 50)
    f = k * k / 4
    d = 2 * D * (1 + f) + 72
    n = N + 4 * d
    r = 32768
    # The discriminant triple is used before the residue sign choices.
    j = 10**4
    check(r // 3 >= j)
    check((416 * 240 * (j + 1) * 5632**j) ** 2 < 2 ** (25 * j))
    check((5632 * (j + 2)) ** 2 < (j + 1) ** 2 * 2**25)
    check((Q(2 * r, 3) + 3 + Q(25, 2) * (Q(r, 3) + 1) / H) / (r - 2) < Q(".8062"))
    check(
        Q(".8062") / 146 + (3 * (1 + Q(1, 146)) / H + 147 * (1 + Q(7, H))) / r
        < Q(".011058")
    )
    check(Q(".011058") * (1 - Q(".1938") / (Q(".8062") + Q(".011058"))) < Q(".00844"))

    # Uniform numerical parameters and the local lower bound.
    check(Q(4, r) < 1 and Q(J * r, 2) - 2 > N)
    check(f == Q(".0361") and d == 20_722_072)
    check(d * (n + 1) / (2 * low_D * N) < Q("1.037"))
    check(d / N < Q(".000127"))
    check((1 + f) / 2 == Q(".51805"))
    shift = (1 + f) / 2 + Q(18, low_D)
    correction = shift * (Q("2.00844") + Q(2 * D, N)) - (1 + f) + 2 * d / N
    slope = Q(".00844") / 2 + Q(2 * D, N)
    check(correction < Q(".0049") and slope < Q(".0044"))
    check(Q(1, 2) - f - Q(".0049") == Q(".4590"))
    check(Q(".4590") > Q("1.0044") * k)
    y = k - Q(1, N)
    check(y**2 / 8 * (Q(".4590") - Q("2.0044") * y / 3) > Q(".003701"))

    # Real bounds on label rows and target rows.
    check(2 * (3 * 6 + 37) + 36 < 2**8)
    check(d < 2**26)
    check(
        (H + 11) * (Q(1, 3 * r) + Q(2, N)) + Q("1.037") * (2 * H + 45) / N
        < Q(".000010174") * (H + 11)
    )
    check((1 + f) * D / 4 + 11 + k * D / 2 < 4_500_000)
    check(91 * 4_500_000 < 2**30)
    check(13 * 4_500_000 + 30 * 950_000 + 13 < 90_000_000)
    check(f + k / (2 * N) + Q(4, low_D) < Q(".037"))
    check(Q(".037") * 90_000_000 / N < Q(".000021"))

    # Scalar weights, integration and rounding.
    ll, ul = log_bounds(Q(2))
    check(log_bounds(Q(24))[1] / (2 * ll) < Q("2.293"))
    check(1 / (4 * ll) + k * k / 8 + Q(1, 4) + Q("2.293") * k * k / 8 < Q(".671"))
    check((1 + f) / (2 * ul) > Q(".747"))
    check(n + 1 < 2**40)
    check(80 * N + 4 * d**2 + d < 10600 * N)
    check(Q(16, low_D) + 2650 * n / (low_D * N) + Q(100 + 2 * 40, N) < Q(".000270"))
    check(Q(1, 12) - f / (4 * ul) < Q(".070314"))
    a = 1 - k
    h = (
        5 * (k**3 + a**3) / 36
        + Q(1, 9)
        - a / 4
        + (k**3 * log_bounds(1 / k)[1] + a**3 * log_bounds(1 / a)[1]) / 6
    )
    check(h / (4 * ll) + Q("2.293") / 2 * (k**2 / 4 - k**3 / 6) < Q(".039802"))
    check(Q(".070314") + Q(".039802") + Q(".000270") + Q(".000021") == Q(".110407"))
    margin = Q(".003701") * H - Q(".110407") - Q(".000010174") * (H + 11)
    check(margin > Q(".000205"))
    print("verified rational estimates with margin", margin)


if __name__ == "__main__":
    main()
