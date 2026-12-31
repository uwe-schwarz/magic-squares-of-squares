"""Check square, strip and leading-term certificates using Python 3."""

from json import loads
from pathlib import Path

import two_changes_low
import two_changes_range
import two_changes_strips


def data(module):
    return loads(Path(module.__file__).with_suffix(".json").read_text())


def check(ok):
    if not ok:
        raise ValueError("incomplete cover")


def main():
    two_changes_low.coverage(data(two_changes_low))
    squares = []
    strips = []
    for row in data(two_changes_range):
        lo, hi, d, e, bits, tuples, count = two_changes_range.verify(row)
        check(bits <= 28 * e and tuples == 20)
        print("square", lo, hi, d, e, bits, count)
        squares.append((lo, hi))
    for row in data(two_changes_strips):
        a, b, d, n, e, s, bits, tuples, count = two_changes_strips.verify(row)
        check(bits <= 28 * e and tuples == 28 and s == d + e)
        print("strip", a, b, s, d, n, e, bits, count)
        strips.append((a, b, s))

    check(len(squares) == len(strips))
    reached = 5
    for (lo, hi), (a, b, s) in zip(squares, strips):
        check(lo <= a <= reached < b <= hi and s <= hi)
        reached = b
    check(reached >= 68)
    print("verified for min(rho,sigma) <=", reached)


if __name__ == "__main__":
    main()
