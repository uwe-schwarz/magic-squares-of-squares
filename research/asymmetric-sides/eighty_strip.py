"""Check the two-change exclusion beginning at slope 68."""

from fractions import Fraction
from json import loads
from math import comb, gcd, lcm, prod
from pathlib import Path

import two_changes_range as squares
import two_changes_strips as strips
from two_changes_check import check


def discriminant(d, a):
    """Scale P and its truncated product q to primitive integral coefficients."""

    def rising(x, n):
        return prod((x + j for j in range(n)), start=Fraction(1))

    half = Fraction(1, 2)
    r = [
        comb(d, i)
        * rising(2 * d + a, i)
        * rising(d + a - i + half, i)
        / rising(half, 2 * i)
        for i in range(d + 1)
    ]
    p = [
        sum(r[i] * comb(2 * i, k + i - d) for i in range(abs(k - d), d + 1))
        for k in range(2 * d + 1)
    ]
    q = [
        sum(p[k - j] * Fraction((-1) ** j * comb(2 * j, j), 4**j) for j in range(k + 1))
        for k in range(2 * d + a)
    ]
    den = lcm(*(x.denominator for x in p + q))
    scale = Fraction(den, gcd(*(int(x * den) for x in p + q)))
    check(all((x * scale).denominator == 1 for x in p + q))
    check(416 * scale * sum(c * 36**i for i, c in enumerate(r)) < 2**295)


def real_cost(i, j, m, c):
    paired = min(abs(i), abs(j)) if i * j > 0 else 0
    return abs(c) * Fraction(583, 100) ** (abs(i) - paired) * 8 ** abs(j) * 9**m


def verify(data):
    square, strip = data
    a, b, d, e, bits, tuples, rows = squares.verify(square)
    check((a, b, d, e, bits, tuples, rows) == (68, 173, 116, 23, 570, 20, 3))
    check(bits < 26 * e)
    lo, hi, d, n, e, cutoff, bits, tuples, rows = strips.verify(strip)
    check(
        (lo, hi, d, n, e, cutoff, bits, tuples, rows)
        == (68, 80, 129, 3, 38, 167, 1016, 28, 4)
    )
    check(bits < 27 * e and a <= lo < hi <= b and d + e == cutoff <= b)
    rows = [strips.unpack(d, n, sign, vec) for sign, vec in strip[-1]]
    bound = max(sum(real_cost(*term) for term in row) for row in rows)
    check(bound < 2**947 and 947 < 28 * (e - n))
    for degree, index in ((27, 0), (27, 1), (28, 0)):
        discriminant(degree, index)
    for height in range(28, 32):
        end = Fraction(163 + height - 28, 2)
        check(81 <= end <= 83 <= b and min(81 - 57, 107 - end) >= 24)
        gain = e * height - n * (end - hi) * (57 * height + 295) / 81
        check(gain > 947)
        print("endpoint", end, "height", height, "gain", gain)


if __name__ == "__main__":
    verify(loads(Path(__file__).with_suffix(".json").read_text()))
