"""Opposite-sign midpoint, 6A < B <= 7A and negative local sign."""

import json
from bisect import bisect_left, bisect_right
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path

from edge_intermediate import check_pole, tables
from midpoint_opposite import check_local, resultant
from midpoint_sectors import parameter, prime


@lru_cache(None)
def ratios(q):
    """Possible values of W_c/W_d for each U^2."""
    _, _, squares = tables(q)
    offsets = defaultdict(list)
    bits = {}
    for z in squares:
        offsets[z[1]].append(z)
        bits[z] = z ** ((q + 1) // 4)
    roots = {i * i % q for i in range(q)}
    inv = pow(2, -1, q)
    out = defaultdict(set)
    for A, B in product(squares, repeat=2):
        a, b = A[1], B[1]
        for C in offsets[(a + b) % q]:
            if bits[C] != bits[B]:
                continue
            for D in offsets[(a - b) % q]:
                if bits[D] != bits[B]:
                    continue
                d = (C[0] - D[0]) * inv
                if (A[0] + d) % q not in roots or (A[0] - d) % q not in roots:
                    continue
                h = C * D.bar()
                out[A * h * B].add(h)
                out[A * h * B.bar()].add(h)
    return out


def possible(q, u, rows):
    """Use the edge calculation restricted to admissible ratios."""
    G, roots, squares = tables(q)
    delta = u**4
    coeff = [defaultdict(lambda: G(0)) for _ in range(7)]
    for i, j, m, values in rows:
        unit = u**i
        for n, c in enumerate(values):
            if c:
                coeff[m][j + n - 2 * i] += c * unit

    result = set()
    valid = ratios(q)[u**2]
    for t in squares:
        h = t**2
        if h not in valid:
            continue
        y2 = 1 + 4 * delta + 6 * h**2 + h**4 * (1 + 4 * delta.bar())
        values = None
        for y in roots(y2):
            if y.bar() * h**2 != y:
                continue
            s2 = (
                1
                + h
                + pow(2, -1, q)
                * delta.bar()
                * h**2
                * ((h - 1) * y + h**3 - h**2 + 5 * h - 1)
            )
            v2 = (
                4 * delta * (1 + h) - 2 * h**3 + 10 * h**2 - 2 * h + 2 + 2 * (h - 1) * y
            )
            for s, v in product(roots(s2), roots(v2)):
                if v * (1 + h**3 * delta.bar()) != s * (y - (1 - h) ** 2):
                    continue
                mixed = v * s.bar() * t * (u ** (-2))
                if mixed[1]:
                    continue
                if values is None:
                    powers = {i: t**i for row in coeff for i in row}
                    values = [
                        sum((c * powers[i] for i, c in row.items()), G(0))
                        for row in coeff
                    ]
                basis = (G(1), y, s, v, s * s.bar(), mixed, v * v.bar())
                result.add(sum((x * v)[0] for x, v in zip(values, basis)) % q)
    return result


def split(filters, limit):
    order = sorted(filters, key=lambda q: (Fraction(len(filters[q]) ** 2, q), q))
    best = None
    M = 1
    sides = [[], []]
    counts = [1, 1]
    for q in order:
        M *= q
        k = 0 if counts[0] <= counts[1] else 1
        sides[k].append(q)
        counts[k] *= len(filters[q])
        score = sum(counts) + prod(counts) * (2 * limit + 1) // M
        if M > 2 * limit and (best is None or score < best[0]):
            best = (score, M, [list(v) for v in sides], list(counts))
    assert best
    return best


def eliminate(limit, filters):
    if not all(filters.values()):
        return 0
    _, M, sides, _ = split(filters, limit)
    check = sorted(
        set(filters) - set(sides[0]) - set(sides[1]),
        key=lambda q: Fraction(len(filters[q]), q),
    )
    sides = sorted(sides, key=lambda v: prod(len(filters[q]) for q in v))

    def values(qs):
        out = [0]
        for q in qs:
            t = M // q * pow(M // q, -1, q)
            out = [(z + e * t) % M for e in filters[q] for z in out]
        return out

    right = sorted(values(sides[1]))
    count = 0
    for x in values(sides[0]):
        for y in (x, x - M, x - 2 * M):
            if y > limit or y + M - 1 < -limit:
                continue
            start = bisect_left(right, -limit - y)
            end = bisect_right(right, limit - y)
            for i in range(start, end):
                n = y + right[i]
                count += 1
                if n and all(n % q in filters[q] for q in check):
                    raise AssertionError(("surviving quotient", n))
    return count


def screen(rows, delta, A, B, p, order, W):
    x, y = parameter(p)
    divisor = p**order
    limit = W // divisor
    filters = {}
    for q in range(3, 252, 4):
        if not prime(q):
            continue
        G, _, _ = tables(q)
        lam = G(x * x - y * y, 2 * x * y) * pow(p, -1, q)
        U = lam ** (A if delta == 1 else A + 2 * B)
        vals = possible(q, U, rows)
        filters[q] = {v * pow(divisor, -1, q) % q for v in vals}
    return limit, eliminate(limit, filters)


def residual(rows, delta, W, rays):
    (u, v, g), (a, b, h) = rays
    p = 5
    min_s = 1 if (a - b) % 2 == 0 else 2
    while p ** (h * min_s) <= W:
        if prime(p):
            r = 0
            while p ** (r * g + h * min_s) <= W:
                s = min_s
                while p ** (r * g + s * h) <= W:
                    A, B = r * u + s * a, r * v + s * b
                    if (A - B) % 2 == 0:
                        yield screen(rows, delta, A, B, p, r * g + s * h, W)
                    s += 1
                r += 1
        p += 4


def verify(delta, polys, lead, outer=7):
    x, y = lead
    rays = [(1, j, x + j * y) for j in (outer - 1, outer)]
    assert min(g for _, _, g in rays) > 0
    costs, tops, edges, checks = [], [], [], []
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
        top, poly = check_local(coeff, delta, -1, rays, lead, step=1, stride=outer - 1)
        assert top.denominator.bit_count() == 1
        tops.append(top.numerator)
        if poly:
            edges.append(poly)
        W = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
        costs.append(W)
        checks.extend(residual(rows, delta, W, rays))
    assert gcd(*tops).bit_count() == 1
    common = gcd(*(resultant(f, g) for f, g in combinations(edges, 2)))
    assert common > 0
    while common % 3 == 0:
        common //= 3
    assert common.bit_count() == 1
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
    verify(1, plus, (-42, 8))
    verify(-1, minus, (-16, 4))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
