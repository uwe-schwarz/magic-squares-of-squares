"""Signed root certificates at a deficient midpoint with opposite edge signs."""

import json
from collections import defaultdict
from itertools import product
from math import comb
from pathlib import Path

from flint import nmod_mat

from intermediate_half import gaussian_prime, orient, power, prime
from intermediate_half import multiply as mul
from intermediate_other import ONE, ZERO, T, divide, multiply, quotient, root
from intermediate_plus import add, at_three, indices, weight
from midpoint_seven import eliminate


def hseries(length, width):
    """Expand H with positive constant term in q and v/2."""
    v = 2 * T
    f = 1 - v**2
    inv = sum((v**j for j in range(0, width, 2)), ZERO)
    W = [inv]
    H = [sum((comb(j, j // 2) * T**j for j in range(0, width, 2)), ZERO)]
    for k in range(1, (length + 1) // 2):
        a = W[-1] - sum((W[j] * W[k - 1 - j] for j in range(k)), ZERO)
        W.append((a * (1024 * v**2 * f)).truncate(width))
        b = W[k] - sum((H[j] * H[k - j] for j in range(1, k)), ZERO)
        H.append(divide((b * H[0] * f).truncate(width), 2))
    return [H[r // 2] if r % 2 == 0 else ZERO for r in range(length)]


def chart(n, terms, axis, length, seed):
    scale = 32 * T * (1 - T**2)
    t = [T] + [ZERO] * (length - 1)
    one = [ONE] + [ZERO] * (length - 1)
    z = [ZERO, scale] + [ZERO] * (length - 2)

    def radical(arg, sign):
        radicand = multiply(arg, arg)
        radicand[2] += scale**2
        return root(radicand, sign * arg[0])

    A = radical(one, 1)
    B = radical(t, 1 if axis in "XW" else -1)
    C = radical(add(one, t), 1 if axis in "WY" else -1)
    D = radical(add(one, t, -1), 1 if axis in "WZ" else -1)

    sums = [[ZERO] * length for _ in range(13)]
    scales = [scale**r for r in range(n + 1)]
    groups = {}
    for coeff, (g, a, b, c, d, _, j, r) in terms:
        if not coeff or r >= length:
            continue
        row = groups.setdefault((g, a, b, c, d), [ZERO] * length)
        row[r] += coeff * scales[r] * T**j
    for factor in (D, C, B, A):
        merged = {}
        for key, row in groups.items():
            value = multiply(factor, row) if key[-1] else row
            if key[:-1] in merged:
                value = add(value, merged[key[:-1]])
            merged[key[:-1]] = value
        groups = merged
    for (g,), row in groups.items():
        sums[g] = row

    r = add(A, z, -1)
    delta = add(C, D, -1)
    t4 = [4 * v for v in t]
    d2 = [2 * v for v in delta]
    f0 = multiply(t4, sums[0])

    def side(g, sign):
        factor = multiply(delta, add(add(A, A), delta, sign))
        a = add(sums[g], multiply(r, sums[g + 3]))
        b = add(sums[g + 8], multiply(r, sums[g + 10]))
        return add(multiply(t4, a), multiply(factor, b))

    f1 = side(1, -1)
    f2 = side(2, 1)
    f3 = multiply(z, add(multiply(t4, sums[3]), multiply(d2, sums[6])))
    p = add(one, t)
    f3 = add(f3, multiply(sums[7], add(multiply(t4, C), multiply(p, d2), -1)))
    f3 = add(f3, multiply(sums[8], add(multiply(t4, p), multiply(C, d2), -1)))
    if axis in "XW":
        assert not any(f3) and not any(any(f[:n]) for f in (f0, f1, f2))
        return
    if axis == "Z":
        C, D, f1, f2 = D, C, f2, f1
    E = add(A, z)
    K = root(multiply(E, add(add(A, A), add(C, D, -1))), seed)
    ratio = quotient(add(E, E), K, seed)
    return add(f0, multiply(K, f1)), add(f3, multiply(z, multiply(ratio, f2)))


def series(n, terms, sign, checks, delta=-1):
    length = n + max((2 * a * n + g - 1) // (b - a) + 1 for a, b, g in checks)
    width = max(((a + b) * n + g - 1) // (2 * a) + 1 for a, b, g in checks)
    f0, f1 = chart(n, terms, "Y" if delta < 0 else "Z", length, 2 * delta)

    def reverse(row):
        out = []
        for r, poly in enumerate(row):
            assert poly.degree() <= n + 1 + 3 * r
            co = poly.coeffs()
            out.append(
                sum(
                    (
                        c * (2 * T) ** (n + 1 + 3 * r - j)
                        for j, c in enumerate(co)
                        if c and n + 1 + 3 * r - j < width
                    ),
                    ZERO,
                )
            )
        return out

    H = hseries(length, width)
    F = add(reverse(f0), multiply(H, reverse(f1)), sign)
    return {
        (r - n, j - n): int(c)
        for r, row in enumerate(F)
        for j, c in enumerate(row.truncate(width).coeffs())
        if c
    }


def verify(n, data, sign, checks, delta=-1):
    assert all(type(x) is int for x in data)
    terms = list(zip(data, indices(n), strict=True))
    for axis in "XW":
        chart(n, terms, axis, n + 1, 0)
    assert not any(any(row) for row in chart(n, terms, "Z", n, -2))
    support = series(n, terms, sign, checks, delta)
    assert all((b - a) * r + 2 * a * j >= g for r, j in support for a, b, g in checks)
    counts = at_three(terms)
    w = sum(abs(c) * weight(col) for c, col in terms)
    return counts, int(w)


def target(p, A, B, q):
    v = gaussian_prime(p)
    r, i = mul(v, v, q)
    u = pow(p, -1, q)
    return power((r * u % q, i * u % q), 2 * (A + 2 * B), q)


def tuples(q, allowed):
    roots = defaultdict(list)
    for i in range(q):
        roots[i * i % q].append(i)
    phase, bit, offsets = {}, {}, defaultdict(list)
    for u in range(q):
        for v in roots[(1 - u * u) % q]:
            z = (u, v)
            w = mul(z, z, q)
            phase[w] = z
            bit[w] = power(z, (q + 1) // 2, q)
    for w in phase:
        offsets[w[1]].append(w)
    inv = pow(2, -1, q)
    for A, B in product(phase, repeat=2):
        a, b = A[1], B[1]
        for C in offsets[(a + b) % q]:
            if bit[C] != bit[B]:
                continue
            for D in offsets[(a - b) % q]:
                if bit[D] != bit[B]:
                    continue
                diff = (C[0] - D[0]) * inv
                up = roots[(A[0] + diff) % q]
                down = roots[(A[0] - diff) % q]
                if not up or not down:
                    continue
                x = mul(A, mul(C, orient(D, -1, q), q), q)
                for e in (-1, 1):
                    U = mul(x, orient(B, -e, q), q)
                    if allowed is not None and (U, e) not in allowed:
                        continue
                    labels = A[0], e * B[0], C[0], D[0]
                    vals = []
                    r, t = phase[A]
                    s, v = mul(phase[C], phase[D], q)
                    w, j = mul(phase[C], orient(phase[D], -1, q), q)
                    for i, k, d in product(up, down, (-1, 1)):
                        if (i * k - d * s) % q:
                            continue
                        K, L = 2 * r * i, 2 * r * k
                        K0, L0 = 2 * t * i, 2 * t * k
                        J = d * v
                        vals.append(
                            (
                                1,
                                K,
                                L,
                                i * k,
                                K0,
                                L0,
                                J,
                                d * w,
                                d * j,
                                J * L,
                                J * K,
                                -J * L0,
                                -J * K0,
                            )
                        )
                    yield (U, e), (a, b), labels, vals


def residues(n, data, q, allowed=None):
    rows = list(tuples(q, allowed))
    pairs = sorted({row[1] for row in rows})
    if not pairs:
        return defaultdict(set)
    pos = {k: i for i, k in enumerate(pairs)}
    terms = list(zip(data, indices(n), strict=True))
    keys = sorted({t[:5] for c, t in terms if c})
    cols = {k: i for i, k in enumerate(keys)}
    powers = sorted({t[5:7] for c, t in terms if c})
    poly = {k: i for i, k in enumerate(powers)}
    M = nmod_mat(len(keys), len(powers), q)
    for coeff, t in terms:
        if coeff:
            a, b = t[5:7]
            M[cols[t[:5]], poly[a, b]] = coeff * (-1) ** ((a + b + 1) // 2) % q
    values = M * nmod_mat(
        [[pow(a, i, q) * pow(b, j, q) % q for a, b in pairs] for i, j in powers], q
    )
    table = [[int(c) for c in r] for r in values.transpose().tolist()]
    output = defaultdict(set)
    for key, pair, labels, factors in rows:
        vec = [0] * 13
        for c, (g, a, b, d, r) in zip(table[pos[pair]], keys):
            vec[g] += (
                c * labels[0] ** a * labels[1] ** b * labels[2] ** d * labels[3] ** r
            )
        for h in factors:
            output[key].add(sum(x * y for x, y in zip(vec, h)) % q)
    return output


def screen(n, data, cases):
    keys = [(p, a, b, g, e) for p, a, b, g, _ in cases for e in (-1, 1)]
    sieve = {key: {} for key in keys}
    for q in range(3, 252, 4):
        if not prime(q):
            continue
        targets = {key: (target(key[0], key[1], key[2], q), key[4]) for key in keys}
        out = residues(n, data, q, set(targets.values()))
        for key, label in targets.items():
            p, _, _, g, _ = key
            sieve[key][q] = {x * pow(p, -g, q) % q for x in out[label]}
    return [
        eliminate(limit, sieve[p, a, b, g, e])
        for p, a, b, g, limit in cases
        for e in (-1, 1)
    ]


def cases(bound):
    a = 1
    while 5 ** (4 * a) <= bound:
        for b in range(6 * a + 1, 13 * a):
            if (a + b) % 2:
                continue
            g = min(3 * a + b, 30 * a - 2 * b)
            p = 5
            while p**g <= bound:
                if prime(p):
                    yield p, a, b, g, bound // p**g
                p += 4
        a += 1


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    counts, bound = verify(20, data, 1, [(1, 6, 9), (1, 9, 12), (1, 13, 4)])
    todo = list(cases(bound))
    checks = screen(20, data, todo)
    print(counts, bound + 1, len(todo), max(c[-1] for c in todo), sum(checks))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
