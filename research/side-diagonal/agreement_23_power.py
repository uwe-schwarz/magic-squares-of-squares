"""Finite check for a nonsimple diagonal gcd at large slope."""

from math import gcd, isqrt

from mixed_common import inverse, mul, reduce_positive, split, unit


def test(q, p, x, pi):
    """Use X=x/B and the generator pi/p in the quadratic field."""
    c, w, B = x
    m, M = 1, q
    while M < 2**240:
        m += 1
        M *= q
    assert m <= 60
    R = M * M
    a = (-c * pow(w, -1, q)) % q
    precision = 1
    while precision < 2 * m:
        a = (a * a + 2) * pow(2 * a, -1, R) % R
        precision *= 2
    assert (a * a - 2) % R == (c + w * a) % q == 0
    X = B * pow(c - w * a, -1, R) % R
    P = (pi[0] + pi[1] * a) * pow(p, -1, R) % R
    exp = (M // q) * (q - 1)

    def form(z):
        t = pow(z, exp, R) - 1
        assert t % M == 0
        return t // M

    u, v, y = form(P * P), form((3 + 2 * a) ** 2), form(X * X - 1)
    d = gcd(gcd(u, v), M)
    if y % d:
        return
    u, v, y, M = u // d, v // d, y // d, M // d
    assert M > 1
    if v % q == 0:
        u, v = v, u
    t = pow(v, -1, M)
    r, k, previous, coeff = u * t % M, 1, M, 0
    while r * r > M:
        a = previous // r
        previous, r = r, previous - a * r
        coeff, k = k, coeff - a * k
    assert (r * v - k * u) % M == 0
    z = k * y * t % M
    assert min(z, M - z) > (abs(k) + r) * 10**26


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    cap = 2**39
    limit = isqrt(cap - 1)
    generators = split(limit)
    sides = [(p, p * p) for p in generators if p < 1100]
    shifts = (mul(inverse, inverse), inverse, (1, 0), unit)
    powers = traces = matches = 0
    for q, pi in generators.items():
        if q % 8 != 1:
            continue
        B, X = q * q, reduce_positive(mul(pi, pi))
        while B < cap:
            powers += 1
            for shift in shifts:
                c, w = mul(X, shift)
                if c >= 4 * B:
                    continue
                assert B < c and c * c - 2 * w * w == B * B and gcd(c, B) == 1
                traces += 1
                for p, pp in sides:
                    if p != q and w % pp == 0:
                        matches += 1
                        test(q, p, (c, w, B), generators[p])
            B, X = B * q, reduce_positive(mul(X, pi))
    print("powers", powers, "traces", traces, "pairs", matches)


if __name__ == "__main__":
    main()
