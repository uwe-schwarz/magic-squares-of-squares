"""Check weighted square and strip certificates for seven roots."""

from fractions import Fraction as Q
from json import loads
from pathlib import Path

import two_changes_range as squares
import two_changes_strips as strips
from two_changes_check import check


def beta(r, s):
    return (Q(11, 10) * (r + Q(3, 78)) + 11 * (1 + Q(7, 78))) / (s + Q(11 * r, 10))


def strip(data, expected, last, cutoff):
    a, b, d, n, e, f, vectors = data
    check((a, b, d, n, e, f) == expected and 0 < d + f <= cutoff and last >= b)
    rows = [strips.unpack(d, n, sign, vec) for sign, vec in vectors]
    strips.check_p(rows, a, d, n, e)
    strips.check_p(rows, b, d, n, e)
    strips.check_q(rows, d, f)
    check(strips.mod3(rows) == 28)
    bound = max(
        sum(abs(c) * Q(583, 100) ** abs(i) * 8 ** abs(j) * 9**m for i, j, m, c in row)
        for row in rows
    )
    bits = int(bound).bit_length()
    order = e - n * (last - b)
    gain = 78 * (order - max(0, order - f) * beta(last, cutoff))
    check(bound < 2**bits and bits <= gain)
    print("strip", a, last, bits, int(gain))
    return bits


def square(data, expected, last, cutoff):
    a, b, d, e, bits, tuples, _ = squares.verify(data)
    check((a, b, d, e, bits, tuples) == (*expected, 20) and a <= last <= b <= cutoff)
    gain = 78 * (e - (cutoff - b) * beta(last, cutoff))
    check(gain >= bits)
    print("square", a, b, bits, int(gain))


def verify(data):
    first, u, v, w, second, z = data
    square(first, (68, 173, 116, 23, 570), 95, 210)
    square(second, (95, 285, 165, 31, 1244), 125, 330)
    bits = strip(u, (68, 71, 108, 3, 35, 35), 78, 210)
    check(bits == 908)
    check(strip(v, (78, 95, 120, 2, 31, -9), 95, 210) == 1241)
    check(strip(w, (95, 105, 130, 2, 38, -19), 105, 330) == 1459)
    check(strip(z, (105, 125, 145, 2, 31, 0), 125, 330) == 1639)
    # With H > 31 the first strip also works through 73.
    c = (Q(2 * 68, 3) + 3 + Q(27, 2) * (Q(68, 3) + 1) / 31) / 66
    check(c < Q(89, 100) and (35 - 6 * c) * 31 > bits)
    check(35 * 31 > bits and 23 * 31 > 570 and 108 + 35 <= 173)


if __name__ == "__main__":
    verify(loads(Path(__file__).with_suffix(".json").read_text()))
