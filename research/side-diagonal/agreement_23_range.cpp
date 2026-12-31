#ifdef _OPENMP
#include <omp.h>
#else
inline bool omp_in_parallel() { return false; }
#endif
#ifdef NDEBUG
#error "Run with assertions enabled."
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <limits>
#include <numeric>
#include <utility>
#include <vector>

// The diagonal gcd is a prime between 2^33 and 2^39. The side
// and auxiliary residue computations use machine integers.
// The last local test is the long case of agreement_23_product.cpp.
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
    Place(I q, Unit u) {
        p = q;
        P = p;
        m = 1;
        while (mpz_sizeinbase(P.get_mpz_t(), 2) <= 288)
            P *= p, ++m;
        assert(m <= 9);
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
    Test(const Place &l, I q, Unit v) : loc(l) {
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
        cap = (abs(k) + r) * Z("1000000000000000000000000000000");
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

using namespace std;

using Bits = unsigned __int128;

// One auxiliary prime r. Encode u+v*sqrt(2) as u*r+v. Use the
// powers of e up to sign to index norm-one classes modulo n.
// If r equals the side prime, omit its restriction.
struct Prime {
    int r, n, P, z;
    vector<vector<int>> options;
    vector<int> idx;
    vector<int> dummy{0};
    Prime(int R, int N, int p, int c, int w) : r(R), n(N), idx(r * r, -1) {
        if (p == r) {
            n = 1;
            return;
        }
        options.resize(n * n * n);
        auto mul = [&](int a, int b) {
            int u = a / r, v = a % r, y = b / r, t = b % r;
            return (u * y + 2 * v * t) % r * r + (v * y + u * t) % r;
        };
        auto neg = [&](int a) { return (r - a / r) % r * r + (r - a % r) % r; };
        int e = 0;
        for (; e < r * r; e++) {
            int u = e / r, v = e % r;
            if ((u * u - 2 * v * v - 1) % r)
                continue;
            int k = 0, t = r;
            do {
                ++k;
                t = mul(t, e);
            } while (t != r && k <= 2 * n);
            if (k == 2 * n)
                break;
        }
        assert(e < r * r);
        // W[i] is the square of the first component of (1+sqrt(2))*e^i.
        vector<int> indices(r * r, -1), W;
        int t = r;
        for (int i = 0; i < n; ++i) {
            assert(indices[t] < 0 && indices[neg(t)] < 0);
            indices[t] = indices[neg(t)] = i;
            int u = mul(t, r + 1) / r;
            W.push_back(u * u % r);
            t = mul(t, e);
        }
        assert(t == neg(r));
        vector<int> inv(r), qr(r);
        for (int i = 0; i < r; i++) {
            qr[i * i % r] = 1;
            for (int j = 1; j < r; j++)
                if (i * j % r == 1)
                    inv[i] = j;
        }
        P = indices[(c * inv[p % r] % r) * r + (w * inv[p % r] % r)];
        z = indices[3 % r * r + 2 % r];
        assert(P >= 0 && z >= 0);
        // Quotient (i+j*sqrt(2))^2/(i^2-2j^2) up to sign.
        for (int i = 0; i < r; i++)
            for (int j = 0; j < r; j++) {
                int d = (i * i - 2 * j * j + 2 * r * r) % r;
                if (!d)
                    continue;
                idx[i * r + j] =
                    indices[(i * i + 2 * j * j) * inv[d] % r * r + 2 * i * j * inv[d] % r];
                assert(idx[i * r + j] >= 0);
            }
        // Corner relation, both additional midpoints and X=w3/w2.
        // Store every admissible x for the three coordinates l,A,B.
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) {
                if (!qr[2 * (W[i] + W[j]) % r])
                    continue;
                for (int k = 0; k < n; k++) {
                    if ((W[i] + W[j] - W[k] - 1) % r)
                        continue;
                    if (!qr[2 * (W[i] + W[k]) % r] || !qr[2 * (W[j] + W[k]) % r])
                        continue;
                    int x = (k - j + n) % n;
                    for (int l = 0; l < n; l++) {
                        int A = (i + n * n - l * x) % n;
                        int B = (j + l * x) % n;
                        options[(l * n + A) * n + B].push_back(x);
                    }
                }
            }
    }
    const vector<int> &get(int k, int l, int a, int b, int g) const {
        if (n == 1)
            return dummy;
        int u = (P * (g - k) + z * a + 500 * n) % n, v = (-P * k + z * b + 500 * n) % n;
        return options[((l % n) * n + u) * n + v];
    }
    template <int R> int residue(unsigned i, unsigned j) const {
        if (n == 1)
            return 0;
        assert(R == r);
        return idx[i % R * R + j % R];
    }
};

// The first six primes have group orders dividing 30.
// Store their six indices in mixed radix. Then lift all four
// parameters modulo 120 for the three remaining primes.
struct Sieve {
    array<Prime, 9> T;
    vector<int> base;
    vector<array<Bits, 160>> filters;
    int hits = 0;
    Sieve(int p, int c, int w, int g)
        : T{Prime(59, 30, p, c, w), Prime(29, 15, p, c, w), Prime(31, 15, p, c, w),
            Prime(19, 10, p, c, w), Prime(11, 6, p, c, w),  Prime(5, 3, p, c, w),
            Prime(17, 8, p, c, w),  Prime(41, 20, p, c, w), Prime(241, 120, p, c, w)} {
        int count = 1;
        for (int i = 0; i < 6; i++)
            count *= T[i].n;
        base.assign(count, -1);
        vector<array<int, 4>> good;
        vector<vector<int>> ids;
        for (int k = 0; k < 30; k++)
            for (int l = 0; l < 30; l++)
                for (int a = 0; a < 30; a++)
                    for (int b = 0; b < 30; b++) {
                        bool fail = false;
                        for (int i = 0; i < 6; i++)
                            if (T[i].get(k, l, a, b, g).empty()) {
                                fail = true;
                                break;
                            }
                        if (fail)
                            continue;
                        good.push_back({k, l, a, b});
                        vector<int> id{0};
                        for (int i = 0; i < 6; i++) {
                            vector<int> next;
                            for (int u : id)
                                for (int x : T[i].get(k, l, a, b, g))
                                    next.push_back(u * T[i].n + x);
                            id.swap(next);
                        }
                        for (int &u : id) {
                            if (base[u] < 0)
                                base[u] = hits++;
                            u = base[u];
                        }
                        ids.push_back(move(id));
                    }

        filters.resize(hits);
        for (size_t h = 0; h < good.size(); h++) {
            auto [k0, l0, a0, b0] = good[h];
            for (int k = k0; k < 120; k += 30)
                for (int l = l0; l < 120; l += 30)
                    for (int a = a0; a < 120; a += 30)
                        for (int b = b0; b < 120; b += 30) {
                            auto &A = T[6].get(k, l, a, b, g);
                            if (A.empty())
                                continue;
                            auto &B = T[7].get(k, l, a, b, g);
                            if (B.empty())
                                continue;
                            auto &C = T[8].get(k, l, a, b, g);
                            if (C.empty())
                                continue;
                            Bits mask = 0;
                            for (int x : C)
                                mask |= (Bits)1 << x;
                            for (int u : ids[h])
                                for (int i : A)
                                    for (int j : B)
                                        filters[u][i * T[7].n + j] |= mask;
                        }
        }
    }

    // Either orientation of the side generator is possible.
    // Test X and its inverse, using simultaneous inversion of w_i.
    bool check(unsigned r, unsigned s) const {
        int direct = 0, inverse = 0;
        auto get = [&](int i, int t) {
            if (t < 0)
                return false;
            direct = direct * T[i].n + t;
            inverse = inverse * T[i].n + (t ? T[i].n - t : 0);
            return true;
        };
        if (!get(0, T[0].residue<59>(r, s)) || !get(1, T[1].residue<29>(r, s)) ||
            !get(2, T[2].residue<31>(r, s)) || !get(3, T[3].residue<19>(r, s)) ||
            !get(4, T[4].residue<11>(r, s)) || !get(5, T[5].residue<5>(r, s)))
            return false;
        int a = base[direct], b = base[inverse];
        if (a < 0 && b < 0)
            return false;
        direct = inverse = 0;
        if (!get(6, T[6].residue<17>(r, s)) || !get(7, T[7].residue<41>(r, s)))
            return false;
        int x = T[8].residue<241>(r, s);
        if (x < 0)
            return false;
        return (a >= 0 && ((filters[a][direct] >> x) & 1)) ||
               (b >= 0 && ((filters[b][inverse] >> (x ? T[8].n - x : 0)) & 1));
    }
};

constexpr I limit = 1L << 39;
// Fermat rejections are one-sided. Every survivor is tested.
bool possible_prime(I d) {
    Z B = d, r;
    for (unsigned b : {2, 3, 5, 7, 11, 13, 17}) {
        Z a = b;
        mpz_powm_ui(r.get_mpz_t(), a.get_mpz_t(), d - 1, B.get_mpz_t());
        if (r != 1)
            return false;
    }
    return true;
}

struct Counts {
    I examined = 0, passed = 0, local = 0;
};
// Enumerate both possibilities for the parameter of exact
// p-order 2g in c=r^2+2s^2, B=|r^2-2s^2|, w=2rs.
Counts run(Power a) {
    auto [A, p, g] = a;
    auto pi = generator(p);
    Sieve sieve(p, pi.c, pi.w, g);
    I step = A * A;
    I examined = 0, passed = 0, local = 0, nr = 0;
    while (2 * nr * nr < 5 * limit)
        ++nr;
    for (int pos : {0, 1}) {
        I first = pos == 0 ? step : 1, stride = 2 * first;
#pragma omp parallel for schedule(dynamic, 8)                                                \
    reduction(+ : examined, passed, local) if (!omp_in_parallel())
        for (I r = first; r < nr; r += stride) {
            if (pos == 0 ? r % (step * p) == 0 : r % p == 0)
                continue;
            I ds = pos == 0 ? 1 : step;
            for (I s = ds; 4 * s * s < 5 * limit; s += ds) {
                I B = abs(r * r - 2 * s * s), c = r * r + 2 * s * s;
                if (B <= (1L << 33) || B >= limit || c >= 4 * B || B % 8 != 1 ||
                    2 * step * step >= 5 * B)
                    continue;
                if (pos == 0 ? s % p == 0 : s % (step * p) == 0)
                    continue;
                ++examined;
                if (!sieve.check(r, s))
                    continue;
                ++passed;
                if (!possible_prime(B))
                    continue;
                I w = 2 * r * s;
                assert(B < c && gcd(c, B) == 1 && w % step == 0 && w % (step * p) != 0);
                assert(Z(c) * c - 2 * Z(w) * w == Z(B) * B);
                Unit x{c, w};
                Place high(B, x);
                assert(Test(high, p, pi).passes(B, x));
                ++local;
            }
        }
    }
    return {examined, passed, local};
}
} // namespace
int main() {
    vector<Power> sides;
    for (I p = 7; 2 * p * p * p * p < 5 * limit; p++) {
        if (p % 8 != 1 && p % 8 != 7)
            continue;
        bool prime = true;
        for (I i = 2; i * i <= p; ++i)
            if (p % i == 0)
                prime = false;
        if (!prime)
            continue;
        for (I A = p, g = 1; A < 1200 && 2 * A * A * A * A < 5 * limit; A *= p, ++g)
            sides.push_back({A, p, g});
    }
    sort(sides.begin(), sides.end(), [](Power a, Power b) { return a.A < b.A; });
    // Split the five longest loops internally. For the other powers
    // assign whole side powers to workers.
    assert(sides.size() > 5);
    vector<Counts> total(sides.size());
    for (int i = 0; i < 5; i++) {
        auto [n, s, t] = total[i] = run(sides[i]);
        cout << sides[i].A << " " << n << " " << s << " " << t << endl;
    }
#pragma omp parallel for schedule(dynamic, 1)
    for (size_t i = 5; i < sides.size(); i++) {
        auto [n, s, t] = total[i] = run(sides[i]);
#pragma omp critical
        cout << sides[i].A << " " << n << " " << s << " " << t << endl;
    }
    Counts all;
    for (auto [n, s, t] : total)
        all.examined += n, all.passed += s, all.local += t;
    cout << "powers " << sides.size() << " examined " << all.examined << " passed "
         << all.passed << " local " << all.local << endl;
}
