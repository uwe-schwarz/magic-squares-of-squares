"""Verify the intermediate midpoint calculation for opposite endpoint signs."""

import json
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

from edge_intermediate import check_pole, possible, tables, terms
from split_y_13 import HALF, ring

# Each adjacent pair covers A < B and A > B respectively.
# The last two fields give the exponents of the unique leading term.
CASES = (
    (1, 1, -2, 4),
    (1, 1, 2, 2),
    (1, -1, -2, 4),
    (1, -1, 6, -4),
    (-1, 1, 0, 4),
    (-1, 1, 4, -2),
    (-1, -1, -2, 4),
    (-1, -1, 4, 0),
)


@lru_cache(None)
def basis(delta, sign, cap, stride=1):
    # The series variables stand for the squares of the local parameters.
    mon, _ = ring(cap, total=True)
    a, b = mon(1), mon(0, stride)
    h = a * b
    K = 1 + 6 * h**2 + h**4
    Y = delta * (K + 4 * a**2 * (1 + b**4)) ** HALF
    L = -1 + 5 * h - h**2 + h**3 + (1 - h) * Y
    if delta == 1:
        N = 1 + h + HALF * b**2 * L
        D = (1 + h) ** 2 - b**2 * (1 - h) ** 2
        Q = HALF * (K + (1 - h**2) * Y) * N ** (-1)
        R = 1 + a * b**3
    else:
        N = -(b**2) * (1 + h) - HALF * L
        D = (1 - h) ** 2 - b**2 * (1 + h) ** 2
        Q = ((1 + h) ** 2 - b**2 * (1 - h) ** 2) * (
            a**2 * (1 + h) + HALF * (1 - h + 5 * h**2 - h**3 + (h - 1) * Y)
        ) ** (-1)
        R = a + b
    I = sign * (D * N ** (-1)) ** HALF
    J = Q**HALF
    C = Y - (1 - h) ** 2
    S, Sc = R * I, R * J
    V, Vc = C * I, C * J
    real = [S * Sc, V * Sc, V * Vc]
    return [[mon(), Y, S, V, *real], [mon(), Y, Sc, Vc, *real]]


def check_local(coeff, delta, sign, rays, lead, step=4, stride=1):
    # The second series variable can carry any positive weight common
    # to the two rays as a lower bound.
    assert 1 <= stride <= min(v for _, v, _ in rays)
    if delta == 1:
        offsets = (
            ((0, 0), (0, 0), (0, 0), (0, 0), (3, 5), (4, 4), (5, 3)),
            ((0, 0), (4, 4), (3, 5), (5, 3), (3, 5), (4, 4), (5, 3)),
        )
    else:
        offsets = (
            ((0, 0), (0, 0), (0, 2), (0, 0), (1, 3), (2, 4), (3, 5)),
            ((0, 0), (4, 4), (1, 1), (3, 5), (1, 3), (2, 4), (3, 5)),
        )
    shifted = []
    for i, j, m, c, k in terms(coeff):
        x, y = offsets[k][m]
        shifted.append((j - i - x, j - (delta + 1) * i - y, k, m, c))
    need = max(g - u * i - v * j for i, j, *_ in shifted for u, v, g in rays)
    cap = max(0, need // 2)
    B = basis(delta, sign, cap, stride)
    value = defaultdict(int)
    for i, j, k, m, c in shifted:
        for (r, s, _), a in B[k][m].items():
            assert s % stride == 0
            x, y = i + 2 * r, j + 2 * (s // stride)
            if any(u * x + v * y <= g for u, v, g in rays):
                value[x, y] += c * a
    for (x, y), a in value.items():
        if a:
            assert all(u * x + v * y >= g for u, v, g in rays)
    # Terms on the outside boundary, with their common monomial removed.
    u, v, h = rays[-1]
    edge = {
        (a - lead[0]) // v: c for (a, b), c in value.items() if c and u * a + v * b == h
    }
    poly = []
    if edge:
        D = lcm(*(c.denominator for c in edge.values()))
        assert D.bit_count() == 1
        assert all((i - min(edge)) % step == 0 for i in edge)
        poly = [int(D * edge.get(i, 0)) for i in range(min(edge), max(edge) + 1, step)]
    return value[lead], poly


def det(rows):
    # Fraction-free elimination also handles the larger boundary polynomials.
    n = len(rows)
    sign, prev = 1, 1
    for i in range(n - 1):
        pivot = next((k for k in range(i, n) if rows[k][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            sign = -sign
        top = rows[i]
        for j in range(i + 1, n):
            below = rows[j]
            for k in range(i + 1, n):
                below[k], rem = divmod(top[i] * below[k] - below[i] * top[k], prev)
                assert rem == 0
        prev = top[i]
    return sign * rows[-1][-1]


def resultant(first, second):
    m, n = len(first) - 1, len(second) - 1
    if not (m or n):
        return gcd(first[0], second[0])
    rows = [
        [0] * i + f + [0] * (k - i - 1)
        for f, k in ((first, n), (second, m))
        for i in range(k)
    ]
    return det(rows)


def small(rows, C, delta, A, B, order):
    # p=5.  The two choices of lambda are conjugates.
    divisor = 5**order
    cap = C // divisor
    allowed = set(range(-cap, cap + 1)) - {0}
    for q in (7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79, 83, 103, 107, 127):
        G, _, _ = tables(q)
        lam = G(-3, 4) * pow(5, -1, q)
        U = lam ** (A if delta == 1 else A + 2 * B)
        values = possible(q, U, G(1), rows)
        allowed = {n for n in allowed if n * divisor % q in values}
        if not allowed:
            return cap, q
    raise AssertionError(sorted(allowed))


def verify(index, polys):
    delta, sign, x, y = CASES[index]
    u, v = (1, 2) if index % 2 == 0 else (2, 1)
    lead = (x, y)
    g, h = x + y, u * x + v * y
    rays = ((1, 1, g), (u, v, h))
    assert min(g, h) > 0
    costs, tops, edges, exceptions = [], [], [], []
    for rows in polys:
        coeff = {}
        for i, j, m, seq in rows:
            assert all(type(z) is int for z in (i, j, m, *seq)) and 0 <= m <= 6
            for r, c in enumerate(seq):
                if c:
                    assert (i, j + r, m) not in coeff
                    coeff[i, j + r, m] = c
        check_pole(coeff)
        top, poly = check_local(coeff, delta, sign, rays, lead)
        if poly:
            edges.append(poly)
        tops.append(top.numerator)
        assert top.denominator.bit_count() == 1
        C = sum(abs(c) * (1, 4, 4, 7, 16, 28, 49)[m] for (_, _, m), c in coeff.items())
        costs.append(C)
        # (A,B) = r*(1,1) + s*(u,v), s even and positive.
        assert C < min(13 ** (2 * h), 5 ** (4 * h))
        r = 0
        while C >= 5 ** (2 * h + r * g):
            exceptions.append(
                small(rows, C, delta, r + 2 * u, r + 2 * v, 2 * h + r * g)
            )
            r += 1
    assert gcd(*tops).bit_count() == 1
    common = gcd(*(resultant(f, g) for f, g in combinations(edges, 2)))
    assert common > 0
    while common % 3 == 0:
        common //= 3
    assert common.bit_count() == 1
    print(
        index + 1,
        len(costs),
        g,
        h,
        max(costs),
        gcd(*tops),
        common,
        exceptions,
        flush=True,
    )


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert len(data) == len(CASES)
    for i, polys in enumerate(data):
        verify(i, polys)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
