"""The interval 11 A < B <= 12 A with opposite endpoint signs."""

import json
from collections import defaultdict
from itertools import combinations
from math import gcd
from pathlib import Path

from edge_intermediate import check_pole, tables, terms
from midpoint_opposite import basis, check_local, resultant
from midpoint_sectors import parameter, prime
from midpoint_seven import possible, screen, verify

CASES = (
    (5, 2, 24, 48),
    (13, 2, 24, 36),
    (17, 2, 24, 34),
    (29, 2, 24, 28),
    (37, 2, 24, 26),
    (41, 2, 24, 26),
    (5, 3, 35, 60),
    (5, 4, 48, 60),
    (5, 4, 46, 60),
)


def integral(rows):
    coeff = {}
    for i, j, m, seq in rows:
        assert all(type(z) is int for z in (i, j, m, *seq)) and 0 <= m <= 6
        for offset, c in enumerate(seq):
            if c:
                key = i, j + offset, m
                assert key not in coeff
                coeff[key] = c
    check_pole(coeff, depth=max(40, max(abs(j - 2 * i) for i, j, _ in coeff) + 5))
    W = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
    return coeff, W


def residual(rows, W):
    skip = {(p, A, B) for p, A, B, _ in CASES}
    p = 5
    while p**24 <= W:
        if prime(p):
            r = 0
            while p ** (14 * r + 24) <= W:
                s = 2
                while p ** (14 * r + 12 * s) <= W:
                    A, B = r + s, 11 * r + 12 * s
                    if (p, A, B) not in skip:
                        yield screen(rows, 1, A, B, p, 14 * r + 12 * s, W)
                    s += 2
                r += 1
        p += 4


def general(polys):
    tops, edges, checks, costs = [], [], [], []
    for rows in polys:
        coeff, W = integral(rows)
        costs.append(W)
        rays = [(1, 11, 14), (1, 12, 12)]
        top, poly = check_local(coeff, 1, -1, rays, (36, -2), step=1, stride=11)
        assert top.denominator.bit_count() == 1 and poly
        tops.append(top.numerator)
        edges.append(poly)
        checks.extend(residual(rows, W))
    assert gcd(*tops).bit_count() == 1
    common = gcd(*(resultant(f, g) for f, g in combinations(edges, 2)))
    assert common > 0
    while common % 3 == 0:
        common //= 3
    assert common.bit_count() == 1
    print(
        1,
        len(costs),
        max(costs),
        len(checks),
        max(x for x, _ in checks),
        sum(n for _, n in checks),
        flush=True,
    )


def coefficients(coeff, A, B, e):
    offsets = (
        ((0, 0), (0, 0), (0, 0), (0, 0), (3, 5), (4, 4), (5, 3)),
        ((0, 0), (4, 4), (3, 5), (5, 3), (3, 5), (4, 4), (5, 3)),
    )
    shifted = []
    for i, j, m, c, k in terms(coeff):
        x, y = offsets[k][m]
        shifted.append((j - i - x, j - 2 * i - y, k, m, c))
    assert 11 * A <= B
    need = max(e - 1 - A * i - B * j for i, j, *_ in shifted)
    cap = max(0, need // (2 * A))
    blocks = basis(1, -1, cap, 11)
    value = defaultdict(int)
    for i, j, k, m, c in shifted:
        for (r, s, _), b in blocks[k][m].items():
            assert s % 11 == 0
            x, y = i + 2 * r, j + 2 * (s // 11)
            if A * x + B * y < e:
                value[x, y] += c * b
    return value


def fixed(p, A, B, e, rows):
    coeff, W = integral(rows)
    a, b = parameter(p)
    M = p**e
    z = -a * pow(b, -1, p) % p
    for _ in range(e.bit_length()):
        z = (z - (z * z + 1) * pow(2 * z, -1, M)) % M
    assert (z * z + 1) % M == 0 and (a + b * z) % p == 0
    u = pow(a - b * z, -2 * A, M)
    values = defaultdict(int)
    for (x, y), c in coefficients(coeff, A, B, e).items():
        if c:
            g = A * x + B * y
            assert g >= 0 and c.denominator.bit_count() == 1
            v = c.numerator * pow(c.denominator, -1, M)
            values[y] += pow(p, g, M) * pow(u, x, M) * v
    assert all(v % M == 0 for v in values.values())

    L = W // M
    allowed = set(range(-L, L + 1))
    for q in range(3, 252, 4):
        if not prime(q):
            continue
        G, _, _ = tables(q)
        U = (G(a * a - b * b, 2 * a * b) * pow(p, -1, q)) ** A
        vals = possible(q, U, rows)
        allowed = {n for n in allowed if n * M % q in vals}
        if not allowed:
            print(p, A, B, e, L, q, flush=True)
            return
    raise AssertionError("surviving quotient")


def main():
    plus, minus, small = json.loads(Path(__file__).with_suffix(".json").read_text())
    general(plus)
    verify(-1, minus, (12, 0), 12)
    assert len(small) == len(CASES)
    for case, rows in zip(CASES, small):
        fixed(*case, rows)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
