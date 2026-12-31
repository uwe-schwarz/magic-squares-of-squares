# A three-eighths bound by the center root

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $N(Y)$ count primitive magic squares of nine distinct positive
integer squares with center $e^2$ and $e\le Y$. There are no
conditions on the prime divisors of any entry. For $Y\ge3$,
$$
 \boxed{N(Y)\le Y^{3/8}\mathcal B(Y)},\qquad
 \mathcal B(Y)=
 \exp\!\left(O\!\left(\frac{\log Y}{\log\log(3Y)}\right)\right).
$$
In particular the count with center **entry** at most $M$ is
$O_\epsilon(M^{3/16+\epsilon})$ for every $\epsilon>0$.
The same root exponent applies when bounding either of the two
largest coefficient corner roots $c,d$, since $e<c<d<\sqrt2 e$.
For the second smallest coefficient corner root $b\le Y$, the
[midpoint gap](../progression-extension/) gives $19d^3<b^4$.
Applying the center estimate at $Y^{4/3}$ therefore gives
$Y^{1/2}\mathcal B(Y)$ grids. For the [least root](least.md)
a different argument gives $Y^{3/5}\mathcal B(Y)$.

We use Salberger's global determinant method and a short
[exclusion of rational maps of degree at most five](quartics.md).
The argument does not require any general finiteness result
for the surface, any classification of curves of unbounded
degree, or a height cutoff obtained by searching. It bounds
the number of possibilities without deciding existence.

## 1. The exceptional curves of degree at most ten

In [coefficient order](README.md) write $V\subset\mathbf P^8$
for the surface of roots $X_{ij}$ with
$X_{ij}^2=E+iA+jB$, $i,j\in\{-1,0,1\}$. A proper point has
nine nonzero pairwise distinct squares. A grid with primitive
positive roots determines a rational point of naive projective
height at most $\sqrt2 e$, since opposite squares sum to $2e^2$.
Conversely the ratios determine the primitive positive roots
uniquely, up to the bounded choices of labeling.

We recall the [surface and section calculation](cubics.md#1-removing-low-degree-curves).
The six quadrics define a geometrically integral complete
intersection of degree $2^6=64$. The only singularities are
ordinary double points. Its minimal resolution $X$ has
$K_X=3H$ with $H$ the pullback of a hyperplane.
There are only finitely many integral curves of degree at most ten
over $\mathbf C$. Indeed the cited calculation already treats all
curves of span at most five. For larger span, the Castelnuovo
bound for a nondegenerate integral curve of degree $\delta\le10$
and span at least six gives arithmetic genus at most four.
The strict transform $C$ has no larger arithmetic genus, since it
maps finitely and birationally onto the original curve. Hence
$$
              C^2=2p_a(C)-2-3\delta<0
$$
using $\delta\ge6$. As before, $H^2>0$, $H\cdot C$ is bounded
and $C^2\ge-2-3\delta$. The Hodge index theorem and the
Néron–Severi lattice give only finitely many possible numerical
classes, each containing at most one such curve.

Among these finitely many curves we need special treatment only
for $\delta\le5$. Their geometric genus is at most one.
Indeed a curve of span $r\le3$ has degree at most $2^{r-1}$
by the quadric cuts, hence genus at most one. For $r\ge4$
use Castelnuovo at degree five.

A curve not defined over $\mathbf Q$ has its rational points
on its intersection with a distinct conjugate, a finite set.
For a curve defined over $\mathbf Q$ omit its finitely many
singular points and pass to the normalization. If this has genus
zero and a rational point, the normalization is $\mathbf P^1$
over $\mathbf Q$. Its map to $V$ has degree $\delta\le5$ and
therefore misses the proper locus by the [real argument](quartics.md).

If the normalization has genus one and a rational point, it is a
fixed elliptic curve. The pullback of a hyperplane has positive
degree. A logarithmic height bound $\log B$ for its image gives
a canonical height bound $O(1+\log B)$ on the elliptic curve,
by comparison of ample heights. The Mordell–Weil lattice of
fixed rank $r_0$ then contributes $O((1+\log B)^{r_0/2})$ points,
including a constant for torsion. Thus all curves of degree at
most five together cost only a fixed power of $\log(2B)$.

## 2. The determinant estimate

Apply [Salberger, *Counting rational points on projective
varieties*, Theorem 0.9(b)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12508)
with $n=8$, degree $64$ and $B=\sqrt2 Y$. The general surface
case allows our nodes. It leaves at most
$$
 B^{3/\sqrt{64}}\mathcal B(B)=B^{3/8}\mathcal B(B)
$$
points off a collection of $O(B^{3/16}\log B)$ geometrically
integral curves of bounded degree. For an integral curve of
degree $\delta$ in this collection, Theorem 1.17 of the same
paper gives $O_\delta(B^{2/\delta}\log B+1)$ points uniformly
in the curve.

* The curves of degree at most five were handled in §1.
* There are only finitely many curves of degrees six through
  ten, contributing $O(B^{1/3}\log B)$ in total.
* For degrees at least eleven the combined contribution is
  $O(B^{3/16+2/11}(\log B)^2)$. The exponent is $65/176<3/8$.

Adding the points off the curves proves the theorem. The
[seven-root count](../three-squarefree-two/least.md) still
applies when only the least root is bounded. For that height,
[the graph of the ratios](least.md) exploits the two additional
midpoints to improve on the seven-root estimate.
