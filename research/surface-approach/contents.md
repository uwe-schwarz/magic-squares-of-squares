# Counting grids with prescribed progression gcds modulo squares

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Consider primitive magic squares of nine distinct positive integer
squares with center root $e\le Y$, where $Y\ge3$. In
[coefficient order](README.md) choose any $m$ of the eight
progressions (rows, columns, diagonals), $2\le m\le8$.
For each selected progression $T$ write $G_T$ for the gcd of
its three roots and $s_T$ for the squarefree part of $G_T$.

Let $\mathcal S$ be a nonempty finite set of allowed tuples
$(s_T)_T$, and let $N_{\mathcal S}(Y)$ count grids with these
tuples. Put
$$
 \Delta_m=64\cdot2^{m-1},\qquad
 \alpha_m=\max\left\{\frac3{\sqrt{\Delta_m}},
              \frac3{2\sqrt{\Delta_m}}+\frac1{11}\right\},
 \qquad
 \mathcal B(Y)=\exp\!\left(O\!\left(
                \frac{\log Y}{\log\log(3Y)}\right)\right).
$$
Then
$$
 \boxed{N_{\mathcal S}(Y)\ll Y^{1/4}\log(2Y)
             +|\mathcal S|\,Y^{\alpha_m}\mathcal B(Y).}          \tag{1}
$$
The constants are independent of the allowed squarefree parts.
For example, two prescribed parts give the exponent $3/(8\sqrt2)$
up to a subpower factor. With three prescribed parts, the
overall bound is $O(Y^{1/4}\log(2Y))$.
The two terms distinguish curves on the same fixed surface
from the estimate applied afresh for each tuple.

**Corollary.** If any three of the eight progression gcds satisfy
$$
                           s_{T_1}s_{T_2}s_{T_3}\le Y^{1/16},
$$
the total count of these grids is $Y^{1/4}\mathcal B(Y)$ at most.
This includes the case of three square gcds, regardless of their
sizes. Indeed $\alpha_3=3/16$, and at most
$Z(1+\log Z)^2$ ordered triples of positive integers have product
at most $Z$, by summing over the first two integers. There are
only $\binom83$ choices of the progressions.
The [least-root version](least-contents.md) uses the same covers
with a second projective embedding to remove the center cutoff.

## 1. Integral coordinates for the selected progressions

For a triple of positive roots $a,b,c$ with $a^2+c^2=2b^2$,
put
$$
           R=2b+a+c,\qquad S=2b-a-c,\qquad T_0=a-c .
$$
Both $R,S$ are positive by strict Cauchy–Schwarz, and
$RS=T_0^2$. With $G=(a,b,c)$, the three divided roots
$a/G,b/G,c/G$ are odd and pairwise coprime. Indeed equality of
parities follows modulo four, and a common odd prime of any
two divides the third. An odd prime dividing both $R/G,S/G$
would divide $b/G$ and $(a+c)/G$, and hence also $(a-c)/G$,
which is impossible. Their orders at 2 have the same parity
since their product is a square. Therefore
$$
       R=\lambda u^2,\qquad S=\lambda v^2,\qquad
       T_0=\lambda uv
$$
for integers $u,v$ with signs chosen accordingly and a squarefree
$\lambda>0$ equal to the squarefree part of either $G$ or $2G$.
The inverse formulas are
$$
 (a,b,c)=\tfrac{\lambda}{4}
   (u^2+2uv-v^2,\ u^2+v^2,\ u^2-2uv-v^2).                       \tag{2}
$$
All roots of the grid are at most $\sqrt2 Y$, so
$|u|,|v|\ll\sqrt{Y/\lambda}$. For fixed $(s_T)_T$ there are
at most $2^m$ choices of the tuple $(\lambda_T)_T$.

## 2. A surface of higher degree with the same height bound

For fixed positive $\lambda_T$ use the projective coordinates

* the nine root coordinates, and
* the four cross products of the two block coordinates for
  each pair of different selected progressions.

Here a block is $(u_T,v_T)$ from (2). These coordinates have
a common projective scaling, of weight two in the blocks.
The preceding integral construction gives rational points
of height $O(Y)$, with an absolute constant, in this embedding.

We verify the geometry, including irreducibility. Over
$\overline{\mathbf Q}$ use the
[full progression cover](../global-descent/progression-cover.md#1-the-full-cover-and-its-half-hyperplane-bundle)
$U$ of $V$. It is integral, of degree $128$ over $V$, and
carries all eight blocks with independently selectable signs
over a general point, modulo simultaneous negation. These facts
also follow directly from the local parametrizations at the
ordinary double points. A loop about a node where just one
progression vanishes flips its block alone. Such loops generate
the whole sign group and act transitively on a general fiber.

In the normalization of that note, multiply the two coordinates
of each selected block by $2/\sqrt{\lambda_T}$ to get (2).
The nine roots and cross products are now quadrics on $U$ with
no common zero, defining a projective image $W_\lambda$.
It is geometrically integral and defined over $\mathbf Q$:
conjugating any square roots merely changes block signs and
leaves the image stable. Equivalently take the closure of the
image given by (2) on the nonzero blocks.
All grids counted in §1 lift since the missing blocks may
be chosen over $\overline{\mathbf Q}$ without changing
the selected coordinates.

Projection $W_\lambda\to V$ on the nine roots is everywhere
defined and finite, as its composite with $U\to W_\lambda$
is finite. Its general fiber has $2^{m-1}$ points.
The cross products record exactly the relative signs of the
selected blocks, since the roots have already fixed each block
up to sign. The hyperplane bundle is the pullback of
$\mathcal O_V(1)$, because the nine projected coordinates are
base point free. Consequently $\deg W_\lambda=\Delta_m$.

## 3. A single finite set of exceptional curves on the base

On $V$ there are only finitely many geometrically integral
curves of degree at most 21. For span at most five this was
proved in [the section calculation](cubics.md#1-removing-low-degree-curves).
For span at least six, Castelnuovo bounds the arithmetic genus
at degree $\delta\le21$ by the function for span six,
$$
           5\binom{k}{2}+k j,\qquad
              \delta-1=5k+j,\quad 0\le j<5 .
$$
This piecewise linear convex function is zero at degree six
and 30 at degree 21. Throughout this range it is strictly
below $1+3\delta/2$. The [same negative-intersection argument](salberger.md#1-the-exceptional-curves-of-degree-at-most-ten)
on the resolution of $V$ proves finiteness.

Every integral curve of degree at most 21 on every $W_\lambda$
maps to one of these curves, since projection is finite and
pulls back the hyperplane bundle. Thus over **all** tuples
together the proper base points coming from such curves cost
$O(Y^{1/4}\log(2Y))$ by the [degree-six exclusion and fixed-curve
count](sextics.md#3-consequence-for-fixed-curves). We count
primitive grids on the base only once here.

## 4. Uniform estimate on each image

Apply [Salberger, Theorems 0.9(b) and 1.17](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12508)
to $W_\lambda$ with height bound $B=C Y$.
The degree and ambient dimension $8+4\binom m2$ depend only on
$m$. The constants are therefore uniform in every $\lambda_T$.
Off the bounded-degree curves the estimate is
$Y^{3/\sqrt{\Delta_m}}\mathcal B(Y)$.
There are $O(Y^{3/(2\sqrt{\Delta_m})}\log Y)$ curves in the
collection. Those of degree at least 22 cost
$O(Y^{1/11}\log Y)$ each. All smaller degrees were handled
simultaneously in §3. Summing over the $O(|\mathcal S|)$
choices proves (1).

For comparison the [direct estimate on the root surface](salberger.md)
applies without any control on the eight gcds. Neither argument
requires a global height bound for rational points.
