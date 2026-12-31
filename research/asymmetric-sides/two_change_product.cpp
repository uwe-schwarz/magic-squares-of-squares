// Products of two normalized prime-power units and their local congruences.
// Verify the two-change gcd product bound. Compile without -DNDEBUG.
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
#include <optional>
#include <string_view>
#include <vector>
namespace {
using Z = mpz_class;
using I = long;
static_assert(std::numeric_limits<I>::digits >= 63);

struct Unit {
    I c, w;
};
struct Power {
    I A, p, g;
};
Unit product(Unit x, Unit y) { return {x.c * y.c + 2 * x.w * y.w, x.c * y.w + x.w * y.c}; }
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
// Work at the place of p where the chosen generator has positive order.
struct Place {
    I p, m;
    Z t, P, Q, e, b;
    Place(Power a, Unit u, I precision = 0, size_t needed = 288) {
        p = a.p;
        P = p;
        m = 1;
        if (precision) {
            while (m < precision)
                P *= p, ++m;
        } else {
            while (mpz_sizeinbase(P.get_mpz_t(), 2) <= needed)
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
        Z y = loc.lambda(1 + X * X);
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
// If the short linear congruence is inconclusive, test this single k
// directly, then use the next precision for all larger k.
bool direct(const Place &loc, I k, I D, Unit x, Power b, Unit u) {
    const auto [B, q, h] = b;
    Z M = loc.P * loc.p;
    assert(loc.m == 2 * k - 1);
    Z X = mod(D * inv(x.c - x.w * loc.t, M), M);
    Z y = inv(1 + X * X, M);
    Z pi = mod((u.c + u.w * loc.t) * inv(q, M), M);
    Z step = mod((3 + 2 * loc.t) * (3 + 2 * loc.t), M);
    I max_j = std::min<I>(
        400, h + 1 +
                 (4 * k * std::bit_width(static_cast<unsigned long>(loc.p)) + 27) /
                     (std::bit_width(static_cast<unsigned long>(q)) - 1));
    for (I j = h + 2; j <= max_j; j += 2) {
        Z plus = mod(y * powmod(pi, 2 * j, M), M), minus = mod(y * powmod(pi, -2 * j, M), M);
        Z z = powmod(step, -j - 1, M);
        for (I i = -j - 1; i <= j + 1; i++) {
            if (z == plus || z == minus)
                return false;
            z = mod(z * step, M);
        }
    }
    return true;
}
} // namespace

// The default covers the entire original range. Larger intervals use
// the slope restriction proved in two-changes-range.md.
int main(int argc, char **argv) {
    I bits = 28;
    if (argc == 2 && std::string_view(argv[1]) == "29")
        bits = 29;
    else if (argc == 2 && std::string_view(argv[1]) == "30")
        bits = 30;
    else if (argc == 2 && std::string_view(argv[1]) == "31")
        bits = 31;
    else if (argc != 1) {
        std::cerr << "usage: two_change_product [29|30|31]\n";
        return 2;
    }
    const bool upper = bits > 28;
    const I lower = upper ? (1L << (bits - 1)) : 0;
    I limit = 1L << bits, bound = (limit - 1) / 7;
    std::vector<bool> prime(bound + 1, true);
    std::vector<Power> list;
    std::vector<Unit> units(bound + 1);
    for (I p = 2; p <= bound; p++)
        if (prime[p]) {
            for (I i = p * p; i <= bound; i += p)
                prime[i] = false;
            if (p % 8 != 1 && p % 8 != 7)
                continue;
            for (I x = p, g = 1; x <= bound; x *= p, ++g)
                list.push_back({x, p, g});
        }
    std::sort(list.begin(), list.end(), [](auto a, auto b) { return a.A < b.A; });
    for (I r = 1; r * r <= 2 * bound; r += 2)
        for (I s = 1; s * s <= bound; s++) {
            I D = std::abs(r * r - 2 * s * s), c = r * r + 2 * s * s;
            if (D <= bound && c < 3 * D && std::gcd(c, D) == 1)
                units[D] = {c, 2 * r * s};
        }
    for (auto [D, p, g] : list) {
        auto [c, w] = units[D];
        assert(D < c && c < 3 * D && c * c - 2 * w * w == D * D && std::gcd(D, c) == 1);
    }
    I rows = 0, pairs = 0, residues = 0;

#pragma omp parallel for schedule(dynamic, 1) reduction(+ : rows, pairs, residues)
    for (size_t ix = 1; ix < list.size(); ++ix) {
        auto a = list[ix];
        auto [A, p, g] = a;
        if (A * A < lower)
            continue;
        I k0 = (3 * g + 1) / 2;
        Place large(a, units[A], 0, upper ? 232 : 288);
        std::optional<Place> small;
        if (upper)
            assert(large.m + 1 <= 31 * g);
        else
            small.emplace(a, units[A], 2 * k0 - 1);
        I count = 0;
        for (auto [B, q, h] : list) {
            I D = A * B;
            if (D >= limit || A <= B)
                break;
            if (p == q || D < lower)
                continue;
            Test high(large, q, units[q], false);
            std::optional<Test> low;
            if (small)
                low.emplace(*small, q, units[q], true);
            ++pairs;
            // The two signs cover both orientations at q. The first prime
            // power has a fixed orientation after simultaneous conjugation.
            I hits = 0;
            for (I sg : {1, -1}) {
                Unit c = product(units[A], {units[B].c, sg * units[B].w});
                c = product(c, {17, -12});
                for (I i = -2; i <= 1; i++, c = product(c, {3, 2})) {
                    if (c.c >= 3 * D)
                        continue;
                    assert(c.c > D && Z(c.c) * c.c - 2 * Z(c.w) * c.w == Z(D) * D &&
                           std::gcd(c.c, D) == 1);
                    if (!high.passes(D, c)) {
                        assert(upper);
                        ++residues;
                        Place retry(a, units[A]);
                        assert(retry.m + 1 <= 31 * g);
                        assert(Test(retry, q, units[q], false).passes(D, c));
                    }
                    if (low && large.m >= 2 * k0 && !low->passes(D, c)) {
                        ++residues;
                        assert(direct(*small, k0, D, c, {B, q, h}, units[q]));
                        for (I k = k0 + 1; 2 * k <= large.m; ++k) {
                            Place mid(a, units[A], 2 * k - 1);
                            if (Test(mid, q, units[q], true).passes(D, c))
                                break;
                            ++residues;
                            assert(direct(mid, k, D, c, {B, q, h}, units[q]));
                        }
                    }
                    ++count;
                    ++hits;
                }
            }
            assert(hits == 4);
        }
        rows += count;
    }
    std::cout << "prime-power pairs " << pairs << " traces " << rows
              << (upper ? " higher precision checks " : " direct checks ") << residues
              << "\n";
}
