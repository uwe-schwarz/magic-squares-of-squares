"""Verify the additional mixed diagonal intervals with one agreement."""

import json
from functools import cache
from pathlib import Path

from mixed_double_change import cost, expanded, points, values
from mixed_high_diagonal import remove


def units(m, x, z, length):
    """Use X=x*t^m and T=z*t, storing even exponents only."""
    assert m % 2 == 1
    n = (length + 1) // 2
    one = [1] + [0] * (n - 1)

    def shift(a, d, k):
        assert d % 2 == 0
        i = min(d // 2, n)
        return [0] * i + [k * b for b in a[: n - i]]

    def add(*a):
        return list(map(sum, zip(*a)))

    def mul(a, b):
        return [sum(a[i] * b[j - i] for i in range(j + 1)) for j in range(n)]

    def divide(a, b):
        assert b[0] == 1
        out = []
        for j in range(n):
            out.append(a[j] - sum(b[i] * out[j - i] for i in range(1, j + 1)))
        return out

    def sqrt(a):
        assert a[0] == 1
        out = [1]
        for j in range(1, n):
            value = a[j] - sum(out[i] * out[j - i] for i in range(1, j))
            assert value % 2 == 0
            out.append(value // 2)
        return out

    u = m + 1
    A = add(one, shift(one, 2 * m, -x * x), shift(one, 2 * u, -((x * z) ** 2)))
    B = add(one, shift(one, 2, z * z), shift(one, 2 * u, -((x * z) ** 2)))
    R = sqrt(add(mul(A, B), shift(one, 2 * u, 9 * (x * z) ** 2)))
    S = divide(add(R, shift(one, u, -3 * x * z)), A)
    U = mul(S, S)
    V = add(U, shift(one, 2, z * z))
    E = sqrt(add(V, shift(V, 2 * m, x * x), shift(S, u, 4 * x * z)))
    F = sqrt(
        add(
            one,
            shift(S, u, -4 * x * z),
            shift(U, 2 * u, (x * z) ** 2),
            shift(one, 2, -z * z),
            shift(U, 2 * m, -x * x),
        )
    )
    powers = (S, one, divide(one, S))

    @cache
    def series(l, j, k):
        assert -1 <= l <= 1
        a = powers[l + 1]
        if j:
            a = mul(a, E)
        if k:
            a = mul(a, F)
        return a

    return series


def left_order(rows, m, d):
    terms = [list(expanded(row, True)) for row in rows]
    a = max(r for row in terms for r, *_ in row)
    b = max(n for row in terms for _, n, *_ in row)
    length = d + a * m + b
    for v in range(1, (length - 1) // m + 2):
        x, z = 4 * v, 4
        series = units(m, x, z, length)
        for row in terms:
            total = [[0] * length for _ in range(4)]
            for r, n, h, j, k, c, coeff in row:
                off = (a - r) * m + b - n
                if off >= length:
                    continue
                coeff *= x ** (a - r) * z ** (b - n)
                l = n - j - h
                for i, t in enumerate(series(l, j, k)[: (length - off + 1) // 2]):
                    total[c][off + 2 * i] += coeff * t
            assert not any(map(any, total)), (m, v)


def check(data):
    lo, hi, d, loss, prime, rows = data
    assert all(type(u) is int for u in data[:5]) and 4 * d > loss >= 0
    assert all(type(u) is int for row in rows for term in row for u in term)
    assert all(
        j in (0, 1) and k in (0, 1) and c in (0, 1)
        for row in rows
        for r, l, n, j, k, c, u in row
    )

    for row in rows:
        for r, l, *_ in expanded(row, False):
            assert l <= 1 and r <= loss
        remove(row, False)
    for m in (lo, hi):
        left_order(rows, m, d)

    bad = set(range(4 * len(points(prime))))
    assert bad
    for row in rows:
        terms = [(values(tuple(col), prime), u) for *col, u in row]
        bad = {i for i in bad if not sum(v[i] * u for v, u in terms) % prime}
    assert not bad

    C = max(sum(cost(tuple(col)) * abs(u) for *col, u in row) for row in rows)
    assert 5**loss * C**4 < 2 ** (loss + 39 * (4 * d - loss))
    print("closed", lo, hi, d, loss, prime, len(rows), C.bit_length())


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [row[:2] for row in data] == [[39, 65], [65, 111]]
    for row in data:
        check(row)


if __name__ == "__main__":
    main()
