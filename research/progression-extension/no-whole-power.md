# Both primes of a large corner survive division by all line gcds

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Take a primitive magic square of nine distinct positive integer squares.
Use the [coefficient order](README.md), in which $a<b<c<d$ are the
roots of the four entries halfway along the sides of the original
magic square. Let $x=c$ or $d$ and let $z_1,z_2$ be the neighboring
coefficient corner roots, $z_3$ the opposite one. Write
$$
     G_i=\gcd(x,z_i),\qquad G=G_1G_2G_3 .
$$

**Theorem.** If $x=p^k q^\ell$ with distinct primes, then
$$
                      \boxed{1<G,\qquad pq\mid x/G.}
$$
In particular, a prime occurring just once in $x$ divides none
of the three other corner roots. The theorem imposes no upper
bound on the primes, exponents or entries.

The three gcds are pairwise coprime and their product divides $x$
by the [corner equations](README.md#2-a-signed-norm-at-a-corner).
The [two-prime theorem](two-primes.md) gives a strictly partial
power in one gcd. Rename that power $p^g$, $0<g<k$. If the other
prime is unshared or shared only partly we are done. Otherwise
$q^\ell$ is shared in full and occurs on just one line. The
following list covers all possible positions, allowing exchange
of the two neighbors.

| Position of $p^g$ | Position of $q^\ell$ | Obstruction |
| --- | --- | --- |
| Side | Same side | [Signed trace divided by one primitive factor](../full-double-support/README.md#2-a-side) |
| Diagonal | Same diagonal | [Product of the two further midpoints](../full-double-support/README.md#3-a-diagonal-and-two-choices-of-sign) |
| Side | Other side | [Two fourth powers and one coordinate divisibility](../full-side-pair/) |
| Diagonal | Side | [Coordinate divisibility retaining a factor of four](../full-mixed/README.md#2-exclusion-when-the-side-is-full) |
| Side | Diagonal | [A fourth power from both other midpoints](../side-diagonal/full-diagonal.md) |

Each row is impossible. The three rows with a full side use
only the seven roots on the three progressions through $x$ for
that exclusion. The two rows with a full diagonal also use
the midpoints between $z_3$ and $z_1,z_2$. This proves the theorem.

## Two consequences for multiplicities

If $q$ is unshared, the only nontrivial gcd is $p^g$.
The [two-exponent proof](../single-side/lifts.md) rules out
both sides. On the [diagonal](../diagonal-series/forty.md) we
have $83g<2k$, hence $k\ge42$ and $k+\ell\ge43$. In particular
$$
          \ell=1\quad\Longrightarrow\quad k\ge42 .
$$
More generally, for every two-prime root $x=c$ or $d$,
$$
                 \boxed{\max(k,\ell)\ge22,\qquad k+\ell\ge43.}
$$
When **both** primes occur in the three gcds, write $p^g,q^h$
for the shared powers. In the mixed row the side comes first.

| Shared powers | Proven restriction | Lower bound for $k+\ell$ |
|---|---|---:|
| [Same side or same diagonal](../partial-double-support/common-interval.md) | $\max(g/k,h/\ell)<1/20$, $\min(g/k,h/\ell)<1/64$ | 86 |
| [Different sides](../asymmetric-sides/) | $\max(g/k,h/\ell)<1/42$ | 86 |
| [A side and a diagonal](../mixed-lines/mixed_twenty_one.md) | $g/k<1/21$, $h/\ell<1/20$ | 43 |

For different sides the [one-change exclusion](../asymmetric-sides/one-change.md)
forces two changes. The [combined interval](../asymmetric-sides/two-change-interval.md)
gives $AB>2^{31}$ and both slopes above 73. A smaller slope at
most 83 would imply $AB<2^{31}$ by the
[last strip](../asymmetric-sides/eighty-strip.md). Thus
$k>42g$ and $\ell>42h$, giving $k,\ell\ge43$.

For a side and a diagonal, use the [sign convention](../side-diagonal/#1-the-three-patterns)
with the shared side first. Agreement of the two sides is
[excluded](../side-diagonal/agreement-12.md). If the primitive
side and diagonal agree, then [the slope bounds](../side-diagonal/)
give $k>175g$ and $\ell>56h$, hence $k+\ell\ge233$.

There are only two possibilities for equality at 43, up to
exchanging the primes.

* Only the diagonal shares a prime, with $g=1$ and $(k,\ell)=(42,1)$.
* The shared side and diagonal agree, with $g=h=1$ and
  $(k,\ell)=(22,21)$, respectively.

These are necessary conditions. Neither pattern gives a known grid.

## When the opposite corner is coprime

The [general two-prime estimate](two-prime-height.md) gives an upper
bound with no requirement on $G_3$. The case $G_3=1$ admits
a sharper estimate.

**Corollary.** If $x=c$ or $d$ has exactly two distinct primes
and $G_3=1$, then, with natural logarithms,
$$
                          \log\log x<600.
$$
This is an effective finiteness result for the primitive grids
in this case. All roots are below $2x$ by the corner equations.
The bound is much too large for enumeration.

Indeed, the theorem leaves only strictly partial powers in
the two neighboring gcds, at least one of which is nontrivial.
The [single-side exclusion](../single-side/lifts.md) requires
both primes to be shared. Two cases remain.

| Primes shared with neighbors | Upper bound for $\log\log x$ |
| --- | ---: |
| Both in the same gcd | [600](../double-series/height.md) |
| Both in different gcds | [10](../asymmetric-sides/two-change-interval.md) |

Both estimates require just the seven roots on the
three progressions through $x$, once the gcd pattern is given.
