# An effective bound at every large corner with two distinct primes

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Here all logarithms are natural.

Let $a<b<c<d$ be the positive square roots of the side midpoints
of a primitive $3\times3$ magic square of nine distinct positive
integer squares. In [coefficient order](README.md) these become
the four corners, with $a,d$ opposite. Put $x=c$ or $x=d$.

**Theorem.** If $x$ has just two distinct prime divisors, then
$$
                         \boxed{\log\log x < 780.}
$$
Every root in this grid is less than $\sqrt2\,x$. In particular
there are effectively only finitely many primitive grids with
this restriction on **either** of the two largest side midpoints.
No restriction on the center or any other prime support is needed.
The bound is far beyond practical enumeration and does not decide
whether such a grid exists.

The argument uses the specific progression equations and explicit
height estimates on curves and products of algebraic numbers.
It does not use the [general height bound](../global-height/).

## 1. Exhausting the possible gcds

Write $x=p^kq^\ell$ and label the neighboring roots $z_1,z_2$
and the opposite root $z_3$. We have $z_3<x$ in both cases.
The corner identity and the three progressions give
$$
 z_1^2+z_2^2=x^2+z_3^2<2x^2,\qquad
              2y_i^2=x^2+z_i^2\quad (1\le i\le3).
$$
The other two roots square to the means of $z_i^2$ and $z_3^2$
for $i=1,2$. This proves the assertion on all nine roots.

The integers $G_i=\gcd(x,z_i)$ are pairwise coprime. A prime
dividing two would divide all four corner roots and hence all
nine roots, since they are odd. By the
[partial-power theorem](no-whole-power.md), at least one $G_i$
is nontrivial and $pq\mid x/(G_1G_2G_3)$. Thus every positive
exponent in a gcd is strictly partial.

Exchange the primes and the neighbors as necessary. Write
$A=p^g$, $B=q^h$ when present, with $0<g<k$, $0<h<\ell$.
The location alone gives the following six patterns. The first
one is impossible by a further application of its height bound.

| $(G_1,G_2,G_3)$ | Upper bound for $\log\log x$ | Proof |
| --- | ---: | --- |
| $(A,1,1)$ | [Excluded](../single-side/lifts.md) | [Single side bound of 150](../single-height/) |
| $(1,1,A)$ | $500$ | [Single diagonal](../single-height/) |
| $(AB,1,1)$ | $600$ | [Two primes on one side](../double-series/height.md) |
| $(1,1,AB)$ | $780$ | [Two primes on one diagonal](../diagonal-jets/quotient.md) |
| $(A,B,1)$ | $10$ | [Combined interval](../asymmetric-sides/two-change-interval.md) |
| $(A,1,B)$ | $780$ | [All three choices of agreeing pair](#2-the-mixed-case) |

The fourth row takes $A\ge B$ by relabeling the primes.
The fifth row uses Christian's (keeperxy) bound $x<10^{6800}$
and $\log(6800\log 10)<10$. Also, the
[one-change exclusion](../asymmetric-sides/one-change.md)
forces agreement of the sides with one another. Both arguments
in this row use only the seven incident roots. An
[independent estimate](../asymmetric-sides/height.md) gives
$\log\log x<10^{10}$ in that row, so even without the sharper
estimate the same argument proves effective finiteness.

## 2. The mixed case

Assume $(G_1,G_2,G_3)=(A,1,B)$. Orient the three elements
$$
                  w_i=(\pm z_i+\sqrt2\,y_i)/x
$$
of norm $-1$ to have positive orders at one chosen place above
$p$. Their orders are $k-g,k,k$ there and have magnitudes
$\ell,\ell,\ell-h$ above $q$. All six are nonzero. Two lines
agree if the corresponding signs at $q$ are equal. The
[sign theorem](../side-diagonal/#1-the-three-patterns) excludes
agreement of all three. Thus exactly one of the pairs below agrees.

Put $\tau=2k/g-1$, $\nu=2\ell/h-1$, $m=\ell/h$. All ranges
allow arbitrary rational ratios. The entries are strict upper
bounds for $\log\log x$.

| Pair | First range | Complementary range |
| --- | --- | --- |
| $1,3$ | $\min(\tau,\nu)<10^{12}$ gives [243](../mixed-bounded-i/) | $\min(\tau,\nu)\ge10^{12}$ gives [780](../diagonal-jets/quotient.md) |
| $1,2$ | $\tau<48$ gives [741](../mixed-bounded-ii/) | $\tau\ge48$ gives [135](../side-diagonal/unbalanced.md) |
| $2,3$ | $m<1024$ gives [20](../mixed-bounded-iii/) | $m\ge1024$ gives [434](../side-diagonal/unbalanced.md) |

For the first row the smaller ratio suffices. Below the threshold,
a Laurent polynomial involving the extra midpoint gives two
equations. Their orders place the solution on a curve with
a point at infinity that the arithmetic coordinates cannot
approach together. Above it, the [genus-five curve](../side-diagonal/mixed-jets.md)
has a genus-three quotient with eight marked points. Interpolation
on a conic, with both signs of one midpoint as evaluation points,
gives $AB<2^{2000}$. A logarithmic form at the smaller prime
then bounds the full root $x$.

The second and third rows require a bound on just one specified
ratio in their first ranges. In the other ranges an approximation
at a single prime suffices, with an explicit denominator estimate
at the other prime. This completes the mixed row and the theorem.

For the full grid there are now sharper conclusions in these
two rows. The [side congruence test](../side-diagonal/agreement-12.md)
excludes agreement of lines 1 and 2. For agreement of 2 and 3,
the [simultaneous test](../side-diagonal/agreement_23_range.md)
gives $B>2^{39}$, $m<2\cdot10^6$ and $\log\log x<22$.
The [diagonal estimate](../mixed-lines/mixed_diagonal_56.md)
and [alternating height inequality](../side-diagonal/agreement_23_ratio.md)
also give $m>56$ and $k/g>175$.
