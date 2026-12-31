"""The open interval 10A < B < 11A for opposite endpoint signs."""

import json
from math import gcd
from pathlib import Path

from edge_intermediate import check_pole
from midpoint_opposite import check_local
from midpoint_seven import screen, verify


def interior(polys):
    delta = 1
    lead = (36, -2)
    x, y = lead
    g, h = x + 10 * y, x + 11 * y
    assert min(g, h) > 0
    rays = [(1, 10, g), (1, 11, h)]
    tops, costs, checks = [], [], []
    for rows in polys:
        coeff = {}
        for i, j, m, seq in rows:
            assert all(type(z) is int for z in (i, j, m, *seq)) and 0 <= m <= 6
            for offset, c in enumerate(seq):
                if c:
                    key = i, j + offset, m
                    assert key not in coeff
                    coeff[key] = c
        check_pole(coeff, depth=max(40, max(abs(j - 2 * i) for i, j, _ in coeff) + 5))
        top, _ = check_local(coeff, delta, -1, rays, lead, step=1, stride=10)
        assert top.denominator.bit_count() == 1
        tops.append(top.numerator)
        W = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
        costs.append(W)
        order = 2 * g + h
        assert W < min(13**order, 5 ** (order + min(2 * g, h)))
        if W >= 5**order:
            checks.append(screen(rows, delta, 3, 31, 5, order, W))
    assert gcd(*tops).bit_count() == 1
    print(
        delta,
        len(costs),
        max(costs),
        len(checks),
        max((n for n, _ in checks), default=0),
        sum(num for _, num in checks),
        flush=True,
    )


def main():
    plus, minus = json.loads(Path(__file__).with_suffix(".json").read_text())
    interior(plus)
    verify(-1, minus, (12, 0), 11)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
