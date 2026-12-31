// Agreement of lines 2 and 3 at a mixed corner. Run with assertions enabled.
#include <unordered_map>
#ifdef NDEBUG
#error "Run with assertions enabled."
#endif
#include <algorithm>
#include <bit>
#include <cassert>

#include <gmpxx.h>
#include <iostream>
#include <limits>
#include <numeric>
#include <vector>
namespace {
using Z = mpz_class;
using I = long;
static_assert(std::numeric_limits<I>::digits >= 63);
// The two builds partition the odd denominators at 2^32.
#ifdef UPPER_HALF
constexpr I bits = 33;
#else
constexpr I bits = 32;
#endif
struct Unit {
    I c, w;
};
struct Power {
    I A, p, g;
};
Z inv(const Z &a, const Z &n) {
    Z v;
    int found = mpz_invert(v.get_mpz_t(), a.get_mpz_t(), n.get_mpz_t());
    assert(found);
    return v;
}
Z mod(const Z &a, const Z &n) {
    Z r;
    mpz_mod(r.get_mpz_t(), a.get_mpz_t(), n.get_mpz_t());
    return r;
}
// Work at the place of the local prime where X has positive order.
struct Place {
    I p, m; // The local prime, called q in the proof.
    Z t, P, Q, e, b;
    Place(Power a, Unit u, I precision = 0) {
        p = a.p;
        P = p;
        m = 1;
        if (precision) {
            while (m < precision)
                P *= p, ++m;
        } else {
            while (mpz_sizeinbase(P.get_mpz_t(), 2) <= 288)
                P *= p, ++m;
        }
        Q = P * P;
        t = mod(-u.c * inv(u.w, p), p);
        for (I i = 1; i < 2 * m; i *= 2)
            t = mod((t * t + 2) * inv(2 * t, Q), Q);
        assert((t * t - 2) % Q == 0 && (u.c + u.w * t) % p == 0);
        e = (P / p) * (p - 1);
        b = lambda((3 + 2 * t) * (3 + 2 * t));
    }
    Z lambda(const Z &u) const {
        Z z;
        mpz_powm(z.get_mpz_t(), u.get_mpz_t(), e.get_mpz_t(), Q.get_mpz_t());
        assert((z - 1) % P == 0);
        return (z - 1) / P;
    }
};
// Reduce the two coefficients once. For each trace it then suffices
// to test the distance of one residue to the nearest multiple of M.
struct Test {
    const Place &loc;
    Z d, M, w, r, k, cap;
    Test(const Place &l, I q, Unit v, bool small) : loc(l) {
        auto &t = l.t;
        Z b = l.b;
        Z pi = mod((v.c + v.w * t) * inv(q, l.Q), l.Q);
        Z a = l.lambda(pi * pi);
        d = gcd(gcd(a, b), l.P);
        M = l.P / d;
        a /= d;
        b /= d;
        assert(M > 1);
        if (b % l.p == 0)
            std::swap(a, b);
        Z ib = inv(b, M);
        Z alpha = mod(a * ib, M);
        Z R = M, K = 0;
        r = alpha;
        k = 1;
        while (r * r > M) {
            Z f = R / r;
            R -= f * r;
            K -= f * k;
            swap(R, r);
            swap(K, k);
        }
        assert((k * a - r * b) % M == 0);
        w = mod(k * ib, M);
        cap = (abs(k) + r) * (small ? Z(400) : Z("1000000000000000000000000000000"));
    }
    bool passes(I D, Unit U) const {
        assert((U.c + U.w * loc.t) % loc.p == 0);
        Z X = mod(D * inv(U.c - U.w * loc.t, loc.Q), loc.Q);
        Z y = loc.lambda(1 - X * X);
        if (y % d != 0)
            return true;
        Z z = mod((y / d) * w, M);
        return z > cap && M - z > cap;
    }
};
Z powmod(const Z &x, I n, const Z &m) {
    Z u = (n < 0 ? inv(x, m) : x), r;
    mpz_powm_ui(r.get_mpz_t(), u.get_mpz_t(), std::abs(n), m.get_mpz_t());
    return r;
}

// Here the local prime is q, and the generator is supported over p.
bool verify_short(const Place &loc, I l, I B, Unit x, Power a, Unit u) {
    auto [A, p, g] = a;
    assert(loc.m == 2 * l - 1);
    Z M = loc.P * loc.p;
    Z X = mod(B * inv(x.c - x.w * loc.t, M), M);
    Z y = inv(X * X - 1, M);
    Z pi = mod((u.c + u.w * loc.t) * inv(p, M), M);
    Z step = mod((3 + 2 * loc.t) * (3 + 2 * loc.t), M);
    I max_j = std::min<I>(400, g + 1 +
                                   (4 * l * std::bit_width((unsigned long)loc.p) + 14) /
                                       (std::bit_width((unsigned long)p) - 1));
    for (I j = g + 2; j <= max_j; j += 2) {
        Z plus = mod(y * powmod(pi, 2 * j, M), M),
          minus = mod(y * powmod(pi, -2 * j, M), M);
        Z z = powmod(step, -j - 1, M);
        for (I i = -j - 1; i <= j + 1; ++i) {
            if (z == plus || z == minus)
                return false;
            z = mod(z * step, M);
        }
    }
    return true;
}
constexpr I limit = 1L << bits;
// Sieve just the progression 1 mod 8. Its first composite with least
// divisor r is at least r^2, which also lies in this progression.
struct Sieve {
    std::vector<bool> flags;
    std::unordered_map<I, Power> powers;
    std::vector<Power> sides;
    Sieve() : flags(limit / 8, true) {
        flags[0] = false;
        for (I r = 3; r * r < limit; r += 2) {
            bool prime = true;
            for (I i = 3; i * i <= r; i += 2)
                if (r % i == 0) {
                    prime = false;
                    break;
                }
            if (!prime)
                continue;
            for (I t = (r * r) / 8; t < limit / 8; t += r)
                flags[t] = false;
            if (r % 8 == 1) {
                for (I v = r * r, h = 2; v < limit; v *= r, ++h)
                    powers[v] = {v, r, h};
            }
            if (r % 8 == 1 || r % 8 == 7) {
                for (I A = r, g = 1; A < 1024 && 2 * A * A * A * A < 5 * limit; A *= r, g++)
                    sides.push_back({A, r, g});
            }
        }
    }
    Power diagonal(I B) const {
        if (B % 8 != 1)
            return {};
        if (flags[B / 8])
            return {B, B, 1};
        auto it = powers.find(B);
        if (it == powers.end())
            return {};
        return it->second;
    }
};
Unit generator(I p) {
    for (I r = 1; r * r <= 2 * p; r += 2)
        for (I s = 1; s * s <= p; s++) {
            I c = r * r + 2 * s * s, w = 2 * r * s;
            if (std::abs(r * r - 2 * s * s) == p && c < 3 * p && std::gcd(c, p) == 1) {
                assert(c * c - 2 * w * w == p * p && c > p);
                return {c, w};
            }
        }
    assert(false);
    return {};
}
} // namespace
int main() {
    Sieve sieve;
    I rows = 0, direct = 0, all = 0;
    for (Power a : sieve.sides) {
        auto [A, p, g] = a;
        auto pi = generator(p);
        I step = A * A;
        for (int pos : {0, 1}) {
            I nr = 0;
            while (2 * nr * nr < 5 * limit)
                ++nr;
            I first = (pos == 0 ? step : 1), stride = 2 * first;
#pragma omp parallel for schedule(dynamic, 1) reduction(+ : rows, direct, all)
            for (I r = first; r < nr; r += stride) {
                if (pos == 0 ? r % (step * p) == 0 : r % p == 0)
                    continue;
                I ds = (pos == 0 ? 1 : step);
                for (I s = ds; 4 * s * s < 5 * limit; s += ds) {
                    I B = std::abs(r * r - 2 * s * s), c = r * r + 2 * s * s;
                    if (
#ifdef UPPER_HALF
                        B < (1L << 32) ||
#endif
                        B >= limit || c >= 4 * B || B % 8 != 1 || 2 * step * step >= 5 * B)
                        continue;
                    if (pos == 0 ? s % p == 0 : s % (step * p) == 0)
                        continue;
                    ++all;
                    auto b = sieve.diagonal(B);
                    auto [D, q, h] = b;
                    if (!q || q == p || std::gcd(r, s) != 1)
                        continue;
                    I w = 2 * r * s;
                    assert(B == D && B < c && std::gcd(c, B) == 1 && w % step == 0 &&
                           w % (step * p) != 0);
                    assert(Z(c) * c - 2 * Z(w) * w == Z(B) * B);
                    Unit x{c, w};
                    Place high(b, x);
                    assert(Test(high, p, pi, false).passes(B, x));
                    for (I l = h + 1; 2 * l <= high.m; ++l) {
                        Place low(b, x, 2 * l - 1);
                        if (Test(low, p, pi, true).passes(B, x))
                            break;
                        ++direct;
                        assert(verify_short(low, l, B, x, a, pi));
                    }
                    ++rows;
                }
            }
        }
        std::cout << A << " " << rows << " " << direct << " " << all << std::endl;
    }
    std::cout << "traces " << rows << " direct " << direct << "\n";
}
