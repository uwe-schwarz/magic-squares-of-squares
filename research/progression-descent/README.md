# Height and unit obstructions from a coefficient corner

**2026-12-29. Proposed AI-generated proofs.**
Unrefereed. The unrestricted existence problem remains open.

The [full-grid search](grid-scan.md) excludes every grid with an
entry at most $10^{24}$. Its [scanner](grid_scan.cpp) tested the
remaining squares for pairs of Pell progressions, with 13,525,388
exact checks after eight modular tests.

The [seven-root search](least-scan.md) excludes even the weaker
configuration with least entry at most $10^{20}$.
For every $M$ the number of primitive seven-root configurations
with least entry at most $M$ is
[$O_\epsilon(M^{5/16+\epsilon})$](../three-squarefree-two/least.md).
For full grids, [the graph of the ratios](../surface-approach/least.md)
gives $O_\epsilon(M^{3/10+\epsilon})$.
The seven-root search uses the height theorem below and a Pell
recurrence. The [scanner](least_scan.cpp) and a separate
[counting program](least_counts.py) agree on 596,402,905 possible
least roots above one, with 7,396,610,923 starting points in total.

The [signed norm and midpoint gap](../progression-extension/) now
locate the only possible prime power at the least corner. At
either of the two largest corners, [two distinct primes](../progression-extension/two-primes.md)
require a partial common factor in an incident line. In particular
neither of those two roots can be a product of two primes.

The earlier [adjacent-corner theorem](adjacent.md) proves that in a
primitive proper grid at least three of the four coefficient
corner roots each have at least two distinct prime factors.
The remaining root is composite as well. This combines the
individual exclusions below with a comparison across the common
edge and the first two of [three Pell square tests](two-indices.md).

The [simultaneous match theorem](match-lifting.md) shows that
**at most one corner** can have two incident progressions in
the same Pell orbit, allowing conjugation. At each of the
other three, the three progressions give three distinct orbits.
If all three progressions there are primitive, that corner root
must have at least **three** distinct prime divisors. Indeed
two prime divisors would give at most two strings of local
signs up to reversal by the [orbit criterion](#1-interpretation-at-primes-away-from-the-center).

The [common-edge](common-edge.md), [diagonal-match](diagonal-match.md)
and [large-pair](large-pair.md) arguments reduce simultaneous
matches to [two cases](simultaneous.md). The
[side](separated.md) and [mixed](mixed-match.md) estimates
bound the ratio of the two indices. A [Laurent approximation](match-expansions.md)
then forces an entire line of indices if the smaller index
is large. A [finite certificate](match-certificate.md)
excludes all such lines and all remaining individual pairs.

The [elementary least-entry theorem](least-entry.md) gives a
polynomial bound at arbitrary prime support. If the least entry
of a proper grid is $x^2$, then
$$
                   \text{greatest entry}<x^7.
$$
It needs just seven entries, gives a stronger bound with a
common part removed and allows a search by least root through
$X$ in $X^{1+o(1)}$ bit operations.

The [second norm argument](defects.md) strengthens the bound on
the largest root $z_3$ to $z_3\ll x^{10/3}$ by a second square
condition and to $z_3<5000x^{16/5}$ using an explicit polynomial
approximation. It still requires only the seven entries.

Using **all nine squares**, the [two-variable approximation](grid-height.md)
gives $z_3<x^{31/10}$, with constant one and no lower cutoff.
Its [exact certificate](grid_height.py) verifies three odd integer
linear forms by power series arithmetic. The argument also proves
that the two integer defects satisfy $D\ge28$ and $N\ge97$.

At a [prime-power least corner](../least-corner-method/) two
parallel progressions force an exact valuation $10g$ for a
combination of second differences. The [uniform bound](../least-corner-method/uniform.md)
removes one arbitrary prime power from the least root, and the
[product comparison](../least-corner-method/product.md) controls
the number of grids for a given primitive product exponent.

The [six-entry height theorem](corner-height.md) uses one fewer
midpoint, with a specified ordering. It gives the explicit bound
$\log e<10^{38}x^2\log^6(10x)$ and at most $x^{o(1)}$
configurations for fixed corner root $x$ in that problem.
None of the height arguments uses the modular sieve.

The [prime corner theorem](prime-corner.md) proves that each
coefficient corner root in a primitive proper grid is composite.
If it is a prime power, exactly one incident progression has
a nontrivial gcd and this gcd is a proper divisor of the root.
The proof combines the one-orbit obstruction below with the
[square quotient lemma](quotients.md).

The [one-step exclusion](one-step.md) uses the remaining entries
and two elliptic curves of rank at most one. At each of the two largest
coefficient corners all three incident lines occupy different
unit orbits. Thus neither of those roots is a prime power.
If all three lines at one such corner are primitive, that root
has at least three distinct prime factors.

The [prime-power estimate](prime-powers.md) bounds all seven
roots effectively from the base prime alone. The possible bases
have summable reciprocals. The [support-removal theorem](removing-primes.md)
gives a polynomial bound on all seven roots in terms of the
cofactor left after deleting arbitrary powers of a prescribed
prime, or several prescribed primes with a common pair of signs.
Neither result requires the corner under consideration to be least.

The [eight-gcd calculation](reciprocity.md) gives quadratic and
quartic character identities linking the individual progressions.
The following separate theorem excludes one pattern of local signs
at a corner, using the computer-assisted Pell calculation.

## What remains open

The proof still allows one match at a smaller corner. Different
progression gcds or distinct local sign patterns can also prevent
any matches. The least-entry bound controls the other entries once
the least root is fixed. It supplies no absolute bound on that
root and no descent producing a smaller proper grid.

## The one-orbit obstruction

Arrange the squared entries in coefficient order $E+iA+jB$ for
$i,j=-1,0,1$. This is a permutation of the magic square. Throughout
this note a **corner** refers to this coefficient array. At any one
corner write $x$ for its root. Let $z_1,z_2$ be the two neighboring
corner roots and $z_3$ the diagonally opposite one. Let $y_j$ be the
root halfway from $x$ to $z_j$. Thus $y_3$ is the center root.

**Theorem.** Suppose $x,z_j,y_j$ are positive rational numbers with
$$
 x^2+z_j^2=2y_j^2\quad (1\le j\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2.                                      \tag{1}
$$
In $\mathbb Q(\sqrt2)$ consider the three elements
$$
                      z_j+y_j\sqrt2 .
$$
If they belong to a single orbit under conjugation and
multiplication by units of norm one in $\mathbb Z[\sqrt2]$, allowing
also an overall sign on each element, then the four corner squares
are **not pairwise distinct**.

Only seven of the nine entries are used. There is no assumption on
primes, heights, Gaussian indices or the two remaining entries. The
main calculation is the [square-value theorem for the Pell sequence](pell.md).
The [finite part](sieve.md) includes the complete reproduction code.

## 1. Interpretation at primes away from the center

In this section assume the four corner squares are pairwise distinct.
For a primitive integral grid the three elements above have the same
absolute norm $x^2$. If they are in one orbit, the three gcds
$\gcd(z_j,y_j)$ are equal, since the transformations are integral
and invertible. A common prime in those gcds would divide all four
corners, hence the entire grid by (1) and the other midpoint identities.
Here all roots are odd, by reduction of the opposite-pair equations
modulo four and primitivity. So in the single-orbit case all three
incident progressions are primitive.

When the three progressions are primitive, every prime of $x$ is
$\pm1\bmod8$. Indeed $z_j^2=2y_j^2$ there with $y_j$ a unit.
At each $p^k\parallel x$, fix a square root of 2 modulo $p$.
Mark for each $j$ the sign in $z_j/y_j=\pm\sqrt2\bmod p$.
The theorem gives the following rule.

> In a grid with four pairwise distinct corner squares, at every
> coefficient corner with three primitive incident
> progressions, at least two of the three strings of signs, indexed
> by the primes of that corner, must differ even up to simultaneous
> reversal of a whole string.

In fact at the two places over $p$, the orders of each element are
$2k,0$ in the order specified by its sign. Matching strings at all
primes after individual conjugations makes the quotients units,
since there are no other places of nonzero finite order. Conversely
unit quotients force matching strings. This also follows by dividing
in the basis $1,\sqrt2$ and checking integrality at the two roots
of 2 modulo $p^{2k}$. Thus the rule applies equally when a single
choice of signs occurs at arbitrarily many primes. In particular
$x=1$ and prime powers are excluded for such corners. The
[prime corner theorem](prime-corner.md) addresses imprimitive
incident progressions separately.

The center shares no prime with such a corner since the diagonal
is primitive. Primes $7\bmod8$ are among the possible corner primes,
whereas they cannot divide a primitive center root.

## 2. Reduction to two unit exponents

Put $q=3+2\sqrt2$ and define $V_j$ by
$$
 q^j=U_j+V_j\sqrt2,\qquad V_j=\frac{q^j-q^{-j}}{2\sqrt2}
 \qquad(j\in\mathbb Z).
$$
The positive units of norm one are the powers of $q$. Indeed a unit
$u>1$ of norm one has integral real part $(u+u^{-1})/2>1$,
which cannot be 2, so the smallest such unit is $q$.

Suppose the four corners are distinct. After sign changes and
conjugations the three elements divided by $x$ can be written
$q^m w,q^n w,w$, respectively, with $w$ of norm $-1$.
Here $m,n$ are distinct nonzero integers. The square of the real
coordinate of a norm $-1$ element $v$ is
$(v^2+v^{-2}-2)/4$. Consequently for
$C=q^{2m}+q^{2n}-1$ the last equality of (1) becomes
$$
             C w^2 + \bar C w^{-2}=6 .
$$
Write $Cw^2=3+Y\sqrt2$ with $Y$ rational. Taking norms gives
$$
 2Y^2=9-C\bar C=8(1+V_m^2+V_n^2-V_{m-n}^2).
$$
Thus $Z=|Y|/2$ is integral. Opposite signs of $m,n$ make the
right side negative since $V_{r+1}>5V_r$ for $r\ge1$. Conjugate
all three together and exchange the two neighboring corners as
needed to obtain $m>n>0$. The identity
$V_n^2-V_{m-n}^2=V_m V_{2n-m}$ yields
$$
             Z^2=1+V_m^2+V_m V_{2n-m}.                       \tag{2}
$$

The [square-value theorem](pell.md) gives $|2n-m|=1$.
But $C>0$ and $\bar C<0$, so $C T^2-6T+\bar C=0$ has only one
positive root. It is $T=q^{-m}$, by $q+q^{-1}=6$. Hence
$w^2=q^{-m}$ and $(q^m w)^2=q^m$, giving $z_3^2=z_1^2$.
Also $(q^n w)^2=q^{\pm1}$ gives $z_2^2=x^2$. This proves the theorem.

## 3. Why two incident lines do not suffice

In the [Bremner example with seven squares](https://oeis.org/A221669),
take $E=425^2$, $A=138600$ and $B=41496$. The corner $E-A-B=23^2$
has two complete incident progressions with other ends $289^2,527^2$
and midpoints $205^2,373^2$. Indeed
$$
      527+373\sqrt2=(577+408\sqrt2)(-289+205\sqrt2).
$$
They occupy one orbit. The opposite corner is $360721$, strictly
between $600^2$ and $601^2$. The example verifies that the two
unit-related lines by themselves cannot support this exclusion.
The other missing square is $E+B=222121$.

## 4. Further local restrictions

The [reciprocity calculation](reciprocity.md) links the eight gcds
without a single-orbit hypothesis. Neither argument rules out
multiple orbits at every corner.
