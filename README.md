# Magic Squares of Squares

This repository collects research notes, proof attempts, exact computations,
and reproducible searches concerning the classical open problem:

> Does there exist a `3 x 3` magic square whose nine entries are pairwise
> distinct positive integer squares?

> [!IMPORTANT]
> **This is an AI-generated mathematical research project, not a human-authored
> proof.** AI systems generated most of the conjectures, proof strategies,
> algebra, code, and exposition under human direction. Uwe Schwarz contributed
> the problem choice, prompts, computing resources, coordination, and review;
> he does not claim authorship of the mathematical results. Nothing here has
> been peer reviewed.

**Next research step.** [Check the geometric argument using all eight
progressions](research/surface-approach/next.md). Dividing each triple of
roots by its own gcd may lower the height enough to improve the count by
the center root. The [first open case](research/surface-approach/next.md#where-the-next-improvement-stalls)
has eight gcds of comparable size.

[Current results](#current-results) · [Research index](#start-here) · [Reproduce the checks](#reproduce-the-checks)

![The Parker Square: seven line sums are 3051, while one diagonal is 4107 and several squares repeat](assets/parker-square.svg)

*The actual Parker Square: all six rows and columns and one diagonal sum to
`3051`; the other diagonal sums to `4107`, and three entries are repeated.
Almost magic is still a respectable distance from magic.*

## Current results

**The general existence problem remains open.** A
[search by the least root](research/progression-descent/grid-scan.md)
gives the proposed strict lower bound **$10^{24}$ for every entry**
of a full grid. The [seven-entry search](research/progression-descent/least-scan.md)
also excludes a weaker configuration for all least roots through
$10^{10}$. A polynomial bound on the other entries makes both
computations finite without a separate cutoff on the center.
They build on [Morgenstern's Pell search](http://multimagie.com/MorgensternMssSmallestEntry.pdf).

The [general height bound](research/global-height/) uses Lavault's
geometry and a dimension argument from the same arithmetic library.
For the nine primitive roots $z_i$ it gives
$\log\max_i |z_i| < A(5,8886)$, where $A$ is the Ackermann function.
Lean 4.36.0 [checked both final theorems](research/global-height/verification.md#completed-replay)
for rational and primitive integer roots, including the geometric
hypotheses on Carlson's family. Lean also checked that existence
is [equivalent to a finite search](research/global-height/verification.md#an-exact-finite-criterion)
over the center and two corner roots below $3^{A(5,8886)}$.
Even writing out that endpoint is beyond reach.

A restriction independent of the center primes concerns **the four
entries halfway along the sides** of the magic square. In a primitive
solution their positive square roots must all be composite.
[Only the smallest](research/progression-extension/) can be a prime
power. The [two largest](research/progression-extension/two-primes.md)
each have at least three prime factors counted with multiplicity.
If either has just two distinct primes, it must share a prime
with another of the four roots. [Neither prime power can be
shared in full](research/progression-extension/no-whole-power.md).
In that case it has [at least 43 prime factors with multiplicity](research/progression-extension/no-whole-power.md#two-consequences-for-multiplicities).
Equality leaves only the exponent pairs $(42,1)$ and $(22,21)$,
up to exchange.
A [two-exponent argument](research/single-side/lifts.md)
rules out sharing just one prime with a neighboring corner.
If one exponent is 1, the other is [at least 42](research/diagonal-series/forty.md).
If both are shared on the same line, [one exponent is at least
65 and the other at least 21](research/partial-double-support/common-interval.md).
If the two primes are shared on different sides in coefficient
order, [both exponents are at least 43](research/asymmetric-sides/)
and $x<10^{6800}$.
For this two-prime root $x$, [all remaining possibilities](research/progression-extension/two-prime-height.md)
give **$\log\log x<780$** with natural logarithms, independently
of the center. Every root is below $\sqrt2\,x$. The bound is too
large for enumeration and leaves existence open.

For either of the two largest side midpoints, multiply the three
gcds of its root with the other side-midpoint roots. If this
product equals the root itself, the root has [at least five
distinct prime divisors](research/progression-extension/four-whole.md).
If the root has exactly three distinct prime divisors and 7
occurs to the first power, [at least two of the primes are
shared](research/three-squarefree-one/#4-arbitrary-exponents-away-from-seven).
For a squarefree root $7qr$, [one prime is shared on the diagonal](research/three-squarefree-two/).
For **any** three distinct prime divisors, with arbitrary positive
exponents, [the number of primitive grids](research/three-squarefree-two/all-three.md)
with such a root at most $Y$ is $O_\epsilon(Y^{1/3+\epsilon})$
for every $\epsilon>0$.

**Counting by one root.** Write $a<b<c<d$ for the four
side-midpoint roots in increasing order. Each row gives an
upper bound $O_\epsilon(Y^{\theta+\epsilon})$ for the number of
primitive grids when just the indicated root is at most $Y$.
There is no condition on the prime factors, and these bounds are
independent of the general height theorem.

| Root bounded by $Y$ | Exponent $\theta$ | Argument |
| --- | ---: | --- |
| $a$, the least root in the grid | $3/5$ | [Height of the three ratios](research/surface-approach/least.md) |
| $b$ | $1/2$ | [Midpoint gap and center bound](research/surface-approach/salberger.md) |
| $c$, $d$ or the center root | $3/8$ | [Global determinant method](research/surface-approach/salberger.md) |

Thus a bound $M$ on the least **entry** gives
$O_\epsilon(M^{3/10+\epsilon})$ grids. Even when only the seven
roots on the three coefficient progressions through one corner
are required, [bounding that corner root](research/three-squarefree-two/least.md)
by $Y$ gives $O_\epsilon(Y^{5/8+\epsilon})$ configurations.

The gcds of the roots on the eight coefficient progressions give
stronger estimates. With three prescribed squarefree parts of
these gcds, [partial covers](research/surface-approach/contents.md)
give $O(Y^{1/4}\log(2Y))$ grids by the center root. The same count
holds by the [least root](research/surface-approach/least-contents.md)
if the product of the squarefree parts of any five such gcds
is at most $Y^{1/24}$.

For all four side midpoints, [the product of their roots](research/three-primitive-characters/all-gcds.md)
is congruent to $1$ or $-1$ modulo 24. This restriction allows
arbitrary common factors between the roots.

If the least entry is $M$, the [greatest entry](research/progression-descent/grid-height.md)
is less than $M^{31/10}$. This uses all nine squares and three
[exact power series calculations](research/progression-descent/grid_height.py).

After dividing all nine roots by their common gcd, write the center as
$e^2$. The four offsets about the center have Gaussian indices, one row of
four integers for each prime dividing `e`. Their **rank** is the number
of linearly independent columns over the rationals. Divide each row by
its gcd and call the largest absolute entry its width.

- **At least three distinct primes are necessary.** The
  [edge inequality](research/prime-support/edge-norm.md) forces rank
  at least three. If all widths equal one, the
  [endpoint theorem](research/endpoints/) forces rank four. In
  particular, a squarefree `e` needs at least four distinct primes.
- **Rank three requires at least nine prime factors with multiplicity.**
  The [rank-three proof](research/rank-three/) gives a lower bound of
  nine for the sum of the widths, one per prime. In particular every
  three-prime `e` with at most eight factors counted with multiplicity
  is excluded.
- **Two different rows must have width above one in rank three.** The
  [one-wide-row proof](research/one-wide-row/) and its
  [extension to more rows](research/one-wide-row/more-rows.md)
  exclude all `e = p^k q r` for distinct primes and arbitrary `k`.
  For example, `p^100 q r` passes the numerical factor count but
  has at most one row of width above one.
- **For exactly three distinct primes the exponents are at least
  `(1,11,11)` or `(7,10,10)` in increasing order**, according as one
  prime is full or none is. A prime is full if it divides none
  of the eight noncentral roots. At least 23 prime factors are
  necessary with multiplicity, or 27 if no prime is full.
  The [three-prime proof](research/three-prime-bound/)
  also gives an explicit upper bound of `log(log(e)) < 2^48` with
  natural logarithms. Even for three primes this leaves a search
  far beyond practical reach.
- **In rank three with up to five distinct primes, a search bound
  is computable.** The [signed curve argument](research/four-prime-curves/)
  allows arbitrary prime powers. Its constants have not been evaluated.
  With [six primes in rank three](research/four-prime-curves/six.md)
  the bound still applies on any fixed curve. For varying relations
  two families remain. A [search up to center root X](research/four-prime-curves/moving-geometry-search.md)
  in these families needs at most $\exp(O((\log X)^{1-\epsilon}))$
  candidates for some effective $\epsilon>0$. This grows more
  slowly than any fixed positive power of $X$. Rank four lies
  outside these results.
- **A squarefree center root with exactly four prime divisors needs
  at least three full primes.** If exactly three are full, their
  four signs have the same product in each row. The
  [signed-root proofs](research/global-gaussian/) and
  [half-angle calculation](research/split-edge/) give these
  restrictions even for arbitrary prime powers if all rows have
  width one. The four-prime case is still open.
- **With exactly four prime divisors, all full, both axes need
  nonsquare products.** Rearrange the entries in coefficient
  order $e^2(1+ia+jb)$. For each of its four outer lines take the
  gcd of the three integer roots. Opposite gcds have nonsquare
  product by the [one-parity proof](research/axial-integers/) and
  [three-to-one proof](research/axial-mixed/remaining/).
  If all four sign products agree, the [two squarefree parts](research/hadamard/twist-pairs.md)
  have product at least 59,335,489. Combining the one-parity proof with
  [Christian's character sieve](research/axial-integers/#corollary-for-four-prime-divisors)
  gives $p^k>10^8$ for each whole prime power $p^k\parallel e$,
  hence $e>10^{32}$ in this case.
- **The case `e = p^2 q r` has a separate proof.** The original filter
  left 16 of 134 classes. The [Laurent certificates](research/laurent-certificates/)
  treat all 1,072 signed systems before size filters. This calculation
  and the [proof for widths `(3,2,1)` and `(2,2,2)`](research/width-six/)
  also allow groups of primes sharing a normalized row up to sign.

The [bounded searches](research/coupled-p2qr-scan/) and
[prime-power rigidity calculations](research/prime-power-rigidity/)
are separate evidence. The largest rational-parameter scan tested
383,106,118,780 unordered pairs through primitive Pythagorean hypotenuse
`H = 5,500,000`. The question of isolated three-offset relations
remains distinct from existence of a full square.

## Finiteness and prime support (2026-12)

Antoine Lavault's preprint [*A Lean 4 proof of finiteness for 3 × 3 magic squares
of distinct rational squares*](https://hexagonmath.org/pdf/2612.08411v1)
reports finiteness up to a common rational square factor. Equivalently,
there are only finitely many primitive integer solutions, possibly none.
Lavault's statement gives no search cutoff. We can retain the
exclusion of curves of low genus and use [two explicit dimension
drops](research/global-height/TwoCuts.lean) to obtain the general
bound above. Our much smaller
[three-prime bound](research/three-prime-bound/) uses a separate
argument. Controlling the primes at which a Gaussian phase product has
a pole lets us apply an explicit height theorem to a quartic equation.
For [four or five distinct primes in rank three](research/four-prime-curves/)
we instead construct a finite list of curves and count how many primes
their points at infinity would need. The [comparison](research/independent-2026-audit/lavault-and-prime-support.md)
explains where these finiteness arguments differ.

[Reference 9 on page 25](https://hexagonmath.org/pdf/2612.08411v1#page=25)
mentions U. Schwarz for the squarefree `p q r` exclusion via
[Drew Carlson's comparison with this project](https://github.com/drew2apps/magic-square-of-squares-lean/blob/b24197c9a763fe8be6679394ca737483718877f7/experiments/centre_primes/nine_three_primes_squarefree/THREE_PRIMES_SQUAREFREE.md#8-agreement-with-schwarzs-proof-and-what-is-his).
The Lean proof does not verify our prime-support arguments.

For `p^2 q r`, Christopher D. Long [reproduced the 134-to-16 reduction][audit]
and [proposes an exclusion of all 16 classes][exclusion] at every height.
We matched all 16 matrices and weights. Our calculation builds on
Long's idea of removing possible denominators with the coupled equations.
It uses newly generated expressions and local expansions at 2. The
width-six proof addresses the two three-prime patterns in
[Long's list at equality][six]. The rank-three proof covers his other
three cases and also treats total widths seven and eight.
It includes a [replacement for a faulty doubled-corner calculation](research/endpoints/README.md#6-the-two-pairs)
in Long's research notes.

[six]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-five-factors.md#the-remaining-cases-at-equality
[audit]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/audits/schwarz-p2qr.md
[exclusion]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md

## Start here

- [Pell equations at the four side midpoints](research/progression-descent/)
  give the composite-root restrictions and a way to search by the
  least entry. Rearranging the entries as $E+iA+jB$ makes the four
  side midpoints the corners of the coefficient array.
  A [gap between the two largest roots](research/progression-extension/)
  rules out prime powers at every other corner than the least.
  [Two parallel progressions](research/least-corner-method/) bound the
  gcd exponents at a prime-power least root. An [absolute estimate
  in terms of the cofactor](research/least-corner-method/uniform.md)
  removes one whole prime power from that root.
  The [character of 3](research/three-primitive-characters/all-gcds.md)
  relates opposite gcds, while [characters at 5, 7 and 17](research/three-primitive-characters/small-primes.md)
  give further restrictions. When the three incident gcds are
  trivial, [three local sign patterns](research/three-primitive-characters/)
  impose fourth-power conditions on entire prime blocks.
  A [product of three Pell elements](research/progression-extension/two-primes.md)
  leads to rational-point calculations over
  [$\mathbb Q(\sqrt2)$](research/side-sextic/) and
  [$\mathbb Q(\sqrt{17})$](research/diagonal-seventeen/).
  For [two partial sides](research/paired-pade/separation.md),
  the larger share exceeds six fifths of the smaller by combining
  [local orders](research/side-agreement/),
  [residue classes](research/pair-local/) and two reciprocal
  [Padé approximants](research/paired-pade/).
  With [only seven of the roots](research/asymmetric-sides/),
  [two simultaneous truncations](research/asymmetric-sides/finiteness.md)
  rule out the last [limiting ratio](research/asymmetric-sides/unbounded.md).
  A [Runge argument](research/asymmetric-sides/runge.md) makes
  the finiteness proof effective. The [weighted four-row bound](research/asymmetric-sides/weighted-height.md)
  gives $x<10^{10^{29}}$, and [at least one of the two shares](research/progression-extension/twentieth.md)
  is below one twentieth. The [remaining sign pattern](research/asymmetric-sides/one-change.md)
  forces [both shares below two ninths](research/progression-extension/both-sides.md)
  and a [product of gcds above $2^{28}$](research/asymmetric-sides/two-change-product.md).
  With a [partial side and a partial diagonal](research/side-diagonal/),
  the [height bounds](research/side-diagonal/height.md)
  cover [comparable exponent ratios](research/side-diagonal/toric.md)
  of any size, including all equal rational ratios. The
  [three choices of agreeing lines](research/progression-extension/two-prime-height.md#2-the-mixed-case)
  now give effective bounds at arbitrary ratios. Both shares are
  [below one twentieth](research/mixed-lines/).
  With [only one nontrivial gcd on a side](research/single-side/),
  if it is a power of one prime, its share is below one sixth
  and the gcd is [at least 71](research/single-side/classes.md)
  and below a million. The
  [rational cubic](research/single-side/height.md) gives a
  first effective bound. The [sharper bound](research/single-height/)
  combines with [congruences in two exponents](research/single-side/lifts.md)
  to exclude the case. With a single prime shared on a diagonal,
  the [shifted congruences](research/single-side/diagonal-lifts.md)
  give a gcd above $10^8$.
  If one side carries **both primes**, a [reduction to plane
  curves](research/double-reduction/), a [boundary argument](research/double-boundary/)
  and [two series in the same variable](research/double-series/)
  give [a uniform height bound](research/double-series/height.md)
  for seven roots. For both primes shared on
  [one side](research/partial-double-support/side-twentieths.md) or
  [one diagonal](research/partial-double-support/diagonal-twentieths.md),
  the smaller share is below one twentieth. On either line, sharing
  [at least half of both exponents](research/partial-double-support/halves.md)
  in the same gcd would contradict Fermat's descent.
  [A calculation of quadratic norms](research/partial-double-support/cube.md)
  forces one of these shares below a third.
  The [last half-power pattern](research/mixed-halves/) on a
  side and a diagonal is also impossible. If the diagonal carries
  both primes, [sixteen Taylor expansions on a genus-five curve](research/diagonal-jets/)
  combine with a [finite list of plane curves](research/diagonal-reduction/)
  to give an explicit height bound at every ratio.
  With both extra midpoints, [interpolation for several primes](research/diagonal-jets-multiple/)
  permits [up to six classes of signs](research/diagonal-jets-multiple/complementary.md)
  under explicit conditions on the shares.
  [At most one corner](research/progression-descent/match-lifting.md)
  can have two incident progressions in the same Pell orbit.
  The [finite check](research/progression-descent/match-certificate.md)
  uses primes through 521.
- [Three center primes](research/three-prime-bound/) traces the case
  split and the upper bound. A [balanced prime](research/two-intermediate-balanced/)
  would give a zero index and is excluded. In both remaining cases
  the three sign rows are mutually orthogonal. At primes
  [5 modulo 8](research/three-prime-next/) the other central gcds
  determine the three ordinary signs up to simultaneous reversal.
  The [calculation at two](research/three-prime-signs/) restricts
  the magnitudes of the exceptional indices.
- [Up to five center primes in rank three](research/four-prime-curves/)
  explains how the relative signs of square roots enter the prime count.
  A [calculation at 2](research/four-prime-curves/dyadic.md) detects
  two different signs at the same direction. For
  [six primes](research/four-prime-curves/six.md) the two remaining
  families have four different rows up to scaling. For each family
  the [exact rows](research/six-prime-extension/) restrict the
  positions and sizes of the gaps from a full row. Above a computable
  bound at least three [outer progressions](research/four-prime-curves/progressions.md)
  have nonsquare gcds of their three roots. Taken together with
  [eight signed forms](research/four-prime-curves/moving-arithmetic-triples.md),
  the outer gcds require at least ten distinct primes outside `6e`.
- [Rank three](research/rank-three/) gives the proof by width list
  with all dependencies, certificates and verification commands.
- [One row of arbitrary width](research/one-wide-row/) combines
  uniform inequalities, simultaneous approximations and a finite
  calculation with Jacobi symbols.
- [Three rows with one width unrestricted](research/variable-width/)
  verifies an interval of exponent ratios with one Laurent calculation.
  [Interpolation at 2](research/variable-width/interpolation.md)
  handles the cases with large coefficients.
- With [two wide rows and a full row](research/two-wide-full/) all
  four pairs of signs must occur. The
  [joint interval bound](research/two-intermediate-full/intervals.md)
  places both intermediate indices above nine tenths of the row
  width in absolute value.
- With [three intermediate rows](research/repeated-directions/) the
  [slope bounds](research/hadamard-intermediate/bands.md) place all
  three magnitudes above five sixths of the width and at least two
  above eight ninths. The [interpolation argument](research/hadamard-intermediate/uniform.md)
  handles simultaneous approach to the full widths.
- [Three corner exceptions](research/intermediate-roots/) exclude
  `e = p^k q^l r` at all exponents if each of the three primes
  divides both roots of some opposite corner pair. The positions
  of those pairs may differ.
- [The projective surface of the nine roots](research/surface-approach/)
  has covering gonality and degree of irrationality 16 in our proposed
  proof. We also obtain dense families over fields of degree eight.
  The [constraints on transformations](research/surface-approach/four.md)
  concern ways of generating new squares from one. Isolated rational
  squares remain possible.
- [The slope Jacobian](research/global-descent/) gives a restriction
  independent of prime count. A proper square would force rational
  rank [at least 384](research/global-descent/all-heights.md) on a
  Jacobian of dimension 321. With exactly three distinct prime divisors
  of the center root, the [lower bound is 484](research/global-descent/intermediate-pairs.md).
  A [simultaneous specialization argument](research/geometric-extension/amplification.md)
  raises the bound to 535 and gives 906 on the larger Jacobian
  of dimension 769, outside finitely many grids and
  [exceptional parameter curves](research/geometric-extension/exceptions.md).
  This rank measures rational points on the Jacobian and differs
  from the Gaussian matrix rank above.
- [Three parallel progressions](research/corner-transformation/) in
  either direction give points of rank at least two on the same
  congruent number curve. A [dependent pair](research/parallel-pair/)
  must satisfy an additional product formula.
  If the rank is exactly two, the
  [directional bound](research/slope-obstruction/directional.md)
  controls the center in terms of the reduced slope.
  On either of the two T quotients, [five marked points](research/geometric-extension/)
  of rank at most three force $\log E<10^{55}$.
  A [surface in a product of three elliptic curves](research/surface-differentials/)
  gives finiteness for each fixed square class of either step.
  The [reciprocity obstruction](research/global-reciprocity/)
  relates the eight progression gcds to the signs of the two
  central parametrizations.
- [Two curves of genus three](research/aligned-curve/) would each
  have at least 56 rational points. A [right triangle test](research/aligned-curve/areas.md)
  raises the required ranks of both Jacobians. Other tests use
  [eight sign directions](research/direction-index/) and
  [two elliptic quotients of the slope curve](research/slope-obstruction/).
  [Christian's vertex theorem](research/hadamard/vertex-ranks.md)
  requires 36 of forty distinct elliptic curves to have rational
  rank at least three, including 16 of rank at least four. A
  [classification over the eighth cyclotomic field](research/free-support/vertex-17.md)
  isolates one exceptional triple, $(5,3,4)$. Two descents using
  [different projections](research/vertex-five/) rule out denominator
  five for every signed product of the four Gaussian phases, so the
  exception cannot occur. A [real quadratic descent](research/vertex-seventeen/)
  excludes denominator 17. [Matching two quartics](research/prime-vertices/)
  excludes **19 more prime denominators**, including 13, 29, 37,
  61, 241 and 1409. At [denominator 41](research/vertex-forty-one/)
  a further covering of degree eight handles a surviving
  class in the second descent. This work builds on Christian's arguments for
  [13](research/hadamard/thirteen-dyadic.md) and
  [29](research/hadamard/twenty-nine.md). His two cases for 25,
  [aligned](research/hadamard/twenty-five.md) and
  [mixed](research/hadamard/mixed-twenty-five.md), exclude that
  composite denominator as well. The aligned case also supplies
  the [adjacent factors used at 13, 61 and 1409](research/prime-vertices/adjacent.md).
  The exclusions concern the reduced denominator of the entire
  product. They allow any number of center primes.
- [Boundary heights with arbitrary prime support](research/free-support/)
  restrict the distribution of Gaussian indices when the gcds of
  the roots on two opposite outer lines of the coefficient array
  are squares. The
  [weighted inequality](research/free-support/weighted.md) also
  applies to intermediate rows.
- [Four-prime endpoint results](research/four-prime-endpoints/)
  give elliptic constraints. With four full rows of the
  [same parity](research/hadamard/) the new lower bound on each
  prime power allows arbitrary exponents. The [three-to-one parity split](research/full-parity-split/)
  and [one balanced prime](research/one-balanced/) have separate
  restrictions on the sizes of the prime powers. In the squarefree
  four-prime case with three full primes, if the fourth divides both
  roots of an opposite edge pair then it [exceeds a billion](research/one-balanced/sieve.md#5-completed-calculation).
  The [three remaining offsets](research/one-balanced/advance.md)
  force `e > 7 × 10^36` in this case.
  A [paired sign calculation](research/four-prime-extension/)
  also works for a matching block with several primes when their
  axial signs agree.
- When one [projective vertex is the cube of another](research/hadamard/cube-relations.md),
  the [prime classes in the six rows](research/cube-extension/)
  require at least 24 or 28 distinct center primes for an unchanged
  corner and at least 36 for an unchanged edge. In the last case
  the [outer lines](research/cube-extension/outer-branches.md)
  raise this to 128 at sufficiently large heights. A
  [disk algorithm](research/cube-extension/enumeration.md)
  gives a theoretical complexity bound for this special family.
- [No proportional pair in ratio two](research/phase-square/) proves that
  one offset phase cannot be the square or inverse square of another.
  The proof includes a quartic-field descent for two edges.
  At [any proportional ratio](research/proportional-columns/),
  at least four distinct primes are needed. If the smaller index
  is at most four fifths of the larger one, at least six are needed.
  All reduced ratios with larger index at most ten are excluded,
  including [two edges at `10:7`](research/proportional-columns/descent.md#two-edges-at-107).
- The [three-term](research/three-term-characters/),
  [unequal](research/unequal-character/) and
  [repeated](research/repeated-six/) coefficient arguments restrict
  multiplicative relations among triples of phases. The
  [paired weights four](research/paired-characters/) and
  [paired weights three and six](research/paired-six/) calculations
  treat relations involving all four phases. The
  [common ordering argument](research/paired-wide/) rules out a
  relation with absolute weights `M,M,N,N` for exactly three
  distinct center primes whenever `0 < M < N`, without bounding
  either weight. With [at most seven center primes](research/paired-wide/README.md#effective-finiteness-with-both-full-directions)
  the argument gives an effective finite search for all such paired
  weights together. The [weights `1,1,2,4`](research/doubled-character/)
  require at least thirteen distinct center primes.
- The [three-offset results](research/three-offsets/) concern seven
  squares around a common center and their elliptic points.
- [Earlier research report](paper/prime-support-restrictions.pdf) - the
  original classification and searches. See the updated notes for the
  corrected block-balance argument and subsequent exclusions.
- [LaTeX source](paper/prime-support-restrictions.tex) - source for the report.
- [Prime-support proof archive](research/prime-support/README.md) - detailed
  derivations, classification notes, scanners, and tests.
- [Literature and claim audit](research/prime-support/literature-audit.md) - a
  bounded source review and explicit novelty caveats.
- [Independent 2026 audit and next-attack map](research/independent-2026-audit/README.md)
  - additional primary sources, incomparable search-height conventions, and a
  tested exact local-index exporter for the 16 `p^2 q r` filter survivors,
  plus the multimagie.com lineage review (Buell/Pech/Morgenstern/Zimmermann/
  Woll/Roberts-Underwood) with its rigidity cross-validation.
- [Coupled-identity scan and modular rigidity](research/coupled-p2qr-scan/README.md)
  - the exact per-class coupled Gaussian system for all 134 `p^2 q r`
  classes: complete scans through `p, q, r <= 2*10^4` (unconditional) and
  through `1.4*10^5` on the 16 survivors, with a proved and verified
  modular-rigidity phenomenon at small auxiliary primes.
- [Prime-power rigidity and targeted reconstruction](research/prime-power-rigidity/README.md)
  - 2-adic half-slope torus engine, exact branch lifting, and the exact
  six-coordinate re-embedding rule that any candidate must pass before it
  is called a magic square.
- [UnsolvedMath problem NT-036](https://www.unsolvedmath.com/problems/NT-036)
  - a public discussion page for the original open problem.
- [Raw UnsolvedMath comment](UNSOLVEDMATH-COMMENT.txt) - copy/paste source with
  unrendered LaTeX and an explicit AI-generation disclosure.

## Reproduce the checks

The main classification scripts below use Python 3.11 or newer.
The regression suite also uses a C++20 compiler (`clang++` or `g++`).
The number field certificates require PARI/GP 2.19.0 or later.
Additional calculations use SymPy or [NumPy and python-flint](research/global-gaussian/)
as specified in their proof directories. The earlier report builds with
[Tectonic](https://tectonic-typesetting.github.io/).

Reconstruct the width lists and verify the integer certificates with the
Python standard library. The [proof guide](research/rank-three/) identifies
the additional mathematical arguments and the PARI/GP calculations.
Use a release with the [2.19.0 correction to `bnfcertify`, item 11](https://fossies.org/diffs/pari/2.17.4_vs_2.19.0/CHANGES-diff.html).
Earlier versions can omit checks in number fields of degree above two.

```sh
python3 research/laurent-certificates/verify.py
python3 research/width-six/verify.py
python3 research/rank-three/verify.py
python3 research/variable-width/verify.py
python3 research/two-wide-full/verify.py
python3 research/two-wide-full/ranges.py
gp -q -f -s 128M research/paired-characters/verify.gp
UNEQUAL_FAMILY=rank gp -q -f -s 64M research/unequal-character/verify.gp
gp -q -f -s 256M research/paired-six/verify.gp
```

For the [three-prime result](research/three-prime-bound/), also see
the [finite checks and dependencies](research/three-prime-bound/README.md#4-verifying-the-reduction).
The numerical height estimate relies on the arguments in the notes.

Run the regression suite with

```sh
make test
```

Rebuild the paper:

```sh
make paper
```

The test suite checks the exact finite classifications against independent
enumerators, validates the monomial-filter counts stage by stage, compiles the
C++ scanners, and compares bounded scanner output with direct reference
implementations. Search bounds and zero counts are documented next to the
corresponding source files.

## Review status

This is a public AI-generated working research archive, not a peer-reviewed
publication. Repeated symbolic, computational, and adversarial AI review is
useful for finding mistakes but is not independent mathematical verification.
The literature search is intentionally described as bounded: absence from the
checked sources is not a priority or novelty proof.

The detailed algebra and executable checks are public so that the claims can
be audited rather than accepted on authority. Independent mathematicians
should treat every theorem here as unverified until they have checked it.

## Contributing

Corrections are especially welcome. Please identify the exact lemma, equation,
classification stage, or test involved and provide a counterexample or a
reproducible derivation where possible. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

- Source code is licensed under the [MIT License](LICENSE) except
  where otherwise indicated. Adaptations in the Lean argument retain
  [Lavault's MIT license](research/global-height/LICENSE-Lavault)
  or the [Apache 2.0 license](research/global-height/LICENSE-abc)
  and [notice](research/global-height/NOTICE-abc) of the arithmetic library.
- The paper, research notes, README files, and artwork are licensed under
  [Creative Commons Attribution 4.0 International](LICENSE-CONTENT).

Attribution may name the **Magic Squares of Squares project** and link to this
repository; it does not need to attribute mathematical authorship to the human
contributor.
