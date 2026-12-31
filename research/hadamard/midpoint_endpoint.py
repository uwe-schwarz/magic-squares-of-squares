"""The boundary B = 11 A for delta = 1 and sigma = -1."""

import json
from itertools import combinations
from math import gcd
from pathlib import Path

from edge_intermediate import check_pole, tables
from midpoint_opposite import check_local, resultant
from midpoint_sectors import parameter, prime
from midpoint_seven import eliminate, possible, screen


def local(rows, h):
    coeff = {}
    for i, j, m, seq in rows:
        assert all(type(z) is int for z in (i, j, m, *seq)) and 0 <= m <= 6
        for offset, c in enumerate(seq):
            if c:
                key = i, j + offset, m
                assert key not in coeff
                coeff[key] = c
    check_pole(coeff, depth=max(40, max(abs(j - 2 * i) for i, j, _ in coeff) + 5))
    _, poly = check_local(coeff, 1, -1, [(1, 11, h)], (h, 0), step=1, stride=11)
    W = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
    return W, poly


def powers(W):
    p = 5
    while p**14 <= W:
        if prime(p):
            a = 1
            while p ** (14 * a) <= W:
                yield p, a
                a += 1
        p += 4


def general(polys):
    edges, costs, checks = [], [], []
    for rows in polys:
        W, poly = local(rows, 14)
        assert poly
        costs.append(W)
        edges.append(poly)
        for p, a in powers(W):
            if p**a >= 61:
                checks.append(screen(rows, 1, a, 11 * a, p, 14 * a, W))
    common = gcd(*(resultant(f, g) for f, g in combinations(edges, 2)))
    assert common > 0
    while common % 3 == 0:
        common //= 3
    assert common.bit_count() == 1
    print(
        len(costs),
        max(costs),
        len(checks),
        max(v for v, _ in checks),
        sum(n for _, n in checks),
        flush=True,
    )


def special(p, a, primes, witness, rows):
    W, _ = local(rows, 10)
    x, y = parameter(p)
    filters = {}
    D = p ** (10 * a)
    mandatory = set(primes)
    assert witness not in mandatory
    for q in range(3, 368, 4):
        if not prime(q):
            continue
        G, _, _ = tables(q)
        U = (G(x * x - y * y, 2 * x * y) * pow(p, -1, q)) ** a
        vals = possible(q, U, rows)
        if q in mandatory:
            assert vals == {0}
            mandatory.remove(q)
            D *= q
        else:
            filters[q] = vals
    assert not mandatory and 0 not in filters[witness]
    L = W // D
    allowed = {q: {v * pow(D, -1, q) % q for v in vals} for q, vals in filters.items()}
    print(p**a, len(set(primes)), witness, L, eliminate(L, allowed), flush=True)


def main():
    plus, _ = json.loads(Path(__file__).with_name("midpoint_eleven.json").read_text())
    general(plus)
    small = json.loads(Path(__file__).with_suffix(".json").read_text())
    cases = [(p, a) for p, a in powers(60**14)]
    assert len(cases) == len(small)
    for (p, a), record in zip(sorted(cases, key=lambda x: x[0] ** x[1]), small):
        special(p, a, *record)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
