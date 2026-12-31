# Counting seven-root configurations by their denominators

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Consider primitive positive integer solutions of
$$
       2y_i^2=x^2+z_i^2\quad(1\le i\le3),\qquad
       z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x,                  \tag{1}
$$
with $x,z_1,z_2,z_3$ pairwise distinct. Primitivity means gcd one
for these seven roots. In a full grid take $x=c$ or $d$ in
[coefficient order](../progression-extension/). Here the other
two midpoints need not exist. There is no restriction on how
many prime divisors occur anywhere.

Put $G_i=(x,z_i)$ and $G=G_1G_2G_3$. Write $R=\operatorname{rad}(x)$
for the product of the distinct primes of $x$. Let $F$ be the
product of the primes of $x$ shared in full, and $T$ the product of
those strictly partially shared. Thus for $p^k\parallel x$,
$$
 p\mid F\iff v_p(G)=k,\qquad
 p\mid T\iff 0<v_p(G)<k .
$$
For $Y\ge3$ write
$\mathcal B(Y)=\exp(O(\log Y/\log\log Y))$, allowing the absolute
constant to vary.

**Theorem.** For $x\le Y$, the number of septuples for which
$$
 \min\left\{ R^{1/2}(FT)^{1/3},\
              R F^{-1/3},\
              R^{3/4}T^{1/6}\right\}\le Z                    \tag{2}
$$
is at most $Z\mathcal B(Y)$. In particular,

* with no full sharing the count is at most $Y^{1/2}\mathcal B(Y)$,
* with $R\le Y^\alpha$ it is at most
  $Y^{1/6+7\alpha/12}\mathcal B(Y)$,
* without conditions it is at most $Y^{3/4}\mathcal B(Y)$.

For the first claim use $RT\le x$ in the first term. For the
second use the same inequality in the third term. The last follows
with $\alpha=1$. Section 3 gives a complementary estimate for
full grids with a prescribed number of distinct prime factors.
Keeping track of the primes omitted from a denominator
[improves the unrestricted exponent to $2/3$](determinant.md).
A [fourth-power argument](five-eighths.md) then gives $5/8$.

## 1. Counting with a small radical

Set $K=\mathbf Q(\sqrt2)$ and $w_i=(z_i+\sqrt2 y_i)/x$. Use the nine
elements
$$
           w_i\quad(1\le i\le3),\qquad
           w_i/w_j,\quad w_i w_j\quad(1\le i<j\le3).
$$
Each is positive of norm $\pm1$. The products are quotients with
one endpoint sign reversed. For each fixed denominator $D$ of one
of these elements the number of septuples is at most $\mathcal B(D)$
for $D\ge3$, and bounded absolutely for smaller $D$.

Indeed [the three genus-three models](ratios.md#1-three-types-of-genus-three-curves)
for individual elements and pair quotients use only (1).
The inequalities required there hold because $z_3<x$ and
$z_i^2<2x^2$. The exceptional pair quotient 1 would give equal
absolute endpoints. From a point of the curve we recover the
three $w_i$ up to bounded choices, hence $z_i/x$ and $y_i/x$
by taking half the difference and $1/(2\sqrt2)$ times the sum
with the inverse. Primitivity gives at most one scale. The
[rank bound](count.md#2-a-rank-bound-from-the-branch-points)
and [uniform point bound](count.md#3-counting-grids) depend
only on the model and are unchanged.

Here $D\mid x^2$. For any fixed squarefree $r\le Y$ there are
at most $\mathcal B(Y)$ integers $D\le Y^2$ with radical $r$.
For large $Y$ the primes up to $\sqrt{\log Y}$ allow at most
$(1+2\log_2 Y)^{\sqrt{\log Y}}$ exponent choices. The other
primes have total exponent at most $4\log Y/\log\log Y$.
At most $2^n$ ordered compositions of positive integers have
sum at most $n$, counting the empty one. Apply this with the
primes in increasing order. Consequently a radical at most
$Z$ in **any one** of the nine elements costs at most
$Z\mathcal B(Y)$ septuples.

## 2. Local multiplicities

By (1) all roots have the same parity, so they are odd. A prime
dividing two $G_i$ would divide all seven roots by the last
equation and the midpoint equations. Thus the $G_i$ are pairwise
coprime. At any $p^k\parallel x$, at least two lines have
$p\nmid z_i$, forcing $2$ to be a square modulo $p$. At either
of the two places above $p$ the three absolute orders of the
$w_i$ are, up to permutation,
$$
                        k,\quad k,\quad k-v_p(G).
$$
This follows by dividing the numerator by its line gcd. If a
denominator remains, the reduced numerator is primitive at $p$,
and its norm fixes the two orders. If none remains, both orders
are zero. Conjugation negates all orders.

For a pair of orders $a,b$ the two corresponding elements have
orders $a-b,a+b$. With equal nonzero absolute orders exactly
one vanishes. With unequal absolute orders neither vanishes.
The number of radicals containing $p$ is therefore

| Prime in $x$ | Among six pairs | Among three individuals |
|---|---:|---:|
| Free | 3 | 3 |
| Strictly partial | 5 | 3 |
| Fully shared | 5 | 2 |

Taking the geometric mean of the six radicals gives
$R^{1/2}(FT)^{1/3}$. For the three individuals the mean is
$RF^{-1/3}$. The geometric mean of these two bounds is the
third term in (2). In each case some radical is at most
the bound. Section 1 proves the theorem.

## 3. A fixed number of primes in a full grid

For fixed $s\ge4$, the number of primitive **full grids** with
$x\le Y$ and exactly $s$ distinct prime divisors of $x$ is at most
$$
                         Y^{1-2/s}\mathcal B(Y).                 \tag{3}
$$
Here and only here the implied constant may depend on $s$.
The [three-prime theorem](all-three.md) gives (3) for $s=3$
by a separate argument.

To see (3), remove the two largest primes occurring to exponent
one, removing all of them if there are fewer than two. Let $M$
be the remaining cofactor. With $t\ge2$ primes to exponent one,
the logarithm of their retained product is at most $1-2/t$
times the logarithm of their original product. This fraction
is at most $1-2/s$. Each repeated prime contributes at most
half the logarithm of its power to $\log\operatorname{rad}(M)$,
and $1/2\le1-2/s$. It follows that
$$
                      \operatorname{rad}(M)\le Y^{1-2/s}.
$$
Section 1 bounds the number of possible $M$. For each, use
[removal of one or two powers](ratios.md#2-removing-one-or-two-prime-powers),
including [different shared lines](separate.md). The removed
primes are never strictly partial. If none was removed, the
individual denominator $x/G_1$ divides $M=x$, so the same
$\mathcal B(Y)$ bound holds. This proves (3).
