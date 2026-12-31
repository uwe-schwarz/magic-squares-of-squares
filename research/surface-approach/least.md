# Counting full grids by the least entry

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $N_{\min}(Y)$ count primitive magic squares of nine distinct
positive integer squares whose least **root** is at most $Y$.
There is no upper cutoff on any other root. Then for $Y\ge3$
$$
 \boxed{N_{\min}(Y)\le Y^{3/5}\mathcal B(Y)},\qquad
 \mathcal B(Y)=\exp\!\left(O\!\left(
                \frac{\log Y}{\log\log(3Y)}\right)\right).
$$
Thus the count with least **entry** at most $M$ is
$O_\epsilon(M^{3/10+\epsilon})$ for every $\epsilon>0$.
This improves the [seven-root exponent](../three-squarefree-two/least.md).
The [center-root estimate](salberger.md) is stronger when
one bounds the center instead. With a condition on five
progression gcds, the [partial covers](least-contents.md)
give $O(Y^{1/4}\log(2Y))$ by the least root alone.

We combine an arithmetic estimate with Salberger's determinant
method on a different projective model. The arithmetic estimate
makes the height of six ratio coordinates small. The graph keeps
all sixteen branches over a general pair of ratios, which is
important for the degree in the determinant estimate.

## 1. A height bound on the graph

Use the [nine-root surface](README.md) $V\subset\mathbf P^8$.
Label the four corner roots in coefficient order by
$x=a<z_2=b<z_1=c<z_3=d$, with $x,z_3$ opposite. Let $y_i$
be the midpoint roots through $x$. We may take all roots
positive and count one labeling at a time.
By the [arithmetic dichotomy](../three-squarefree-two/ratio-height.md),
apart from $O(Y^{3/5}\mathcal B(Y))$ possibilities for the
seven roots, the rational map
$$
  w_i=(z_i+\sqrt2 y_i)/x,\qquad
  w_i/w_j=r_{ij}+\sqrt2 s_{ij},\qquad
  Q=[1:r_{12}:s_{12}:r_{13}:s_{13}:r_{23}:s_{23}]
$$
has $H(Q)\ll Y^{9/5}$. These are rational functions over
$\mathbf Q$ after separating the two coefficients. The map is
regular on $x\ne0$ since $w_i^{-1}=(-z_i+\sqrt2 y_i)/x$.
The two remaining positive roots are determined by the corners.

Let $S\subset\mathbf P^8\times\mathbf P^6$ be the Zariski closure
of the graph with reduced structure.
Write $L,D$ for the two hyperplane classes restricted to $S$.
For an integer $m\ge1$ embed $S$ by the Segre–Veronese map of
bidegree $(1,m)$. Its height on a rational pair is the product
of the two heights with the second raised to the power $m$,
using all the monomials with coefficient one. Indeed primitive
integer coordinate vectors give another primitive vector.
The [seven-root estimate](../progression-descent/least-entry.md)
gives $H([X])=d\le Y^{7/2}$ on $V$. Take $m=40$. Our remaining
points on the graph have height at most
$$
                  B=C_0 Y^{7/2+40(9/5)}=C_0 Y^{151/2}          \tag{1}
$$
for an absolute $C_0$.

## 2. Why the second projection contributes 96

Over $\mathbf C$ put $p=w_1/w_3$ and $q=w_2/w_3$.
Since the conjugate expressions for $w_i/w_j$ are their
inverses, a linear change of coordinates gives
$$
          Q=[1:p:q:p^{-1}:q^{-1}:p/q:q/p].
$$
The closure of this torus has degree six. In homogeneous
coordinates $p=s/u$, $q=t/u$ the seven coordinates become
the cubics $stu$ and all six permutations of $s^2t$.
Their base points are precisely the three coordinate points,
simple with no further base points after one blowup each,
as the two linear leading terms at each point are independent.
The map is birational on the torus and its divisor has square
$3^2-3=6$.

For general $p,q$, the corner relation gives
$$
      (p^2+q^2-1)w_3^4-6w_3^2+(p^{-2}+q^{-2}-1)=0 .            \tag{2}
$$
The leading and constant coefficients and the discriminant in
$w_3^2$ are generically nonzero, as seen already at $p=q=1$.
Thus there are four distinct nonzero values of $w_3$. Each gives
the three $w_i$ and hence, with $x=1$, the three pairs
$$
           z_i=(w_i-w_i^{-1})/2,\qquad
           y_i=(w_i+w_i^{-1})/(2\sqrt2).
$$
Equation (2) is exactly the remaining relation on these seven
coordinates. The other two roots satisfy
$2r_i^2=z_i^2+z_3^2$ for $i=1,2$ and have independent sign
choices. The construction proves dominance. No zero locus of
one of these roots can dominate the torus since it is a proper
closed subset of the integral surface $V$. The boundary of the
graph likewise cannot dominate. Thus the generic degree is
$4\cdot4=16$ and
$$
          D^2=96,\qquad
          \Delta=\deg S_{(1,m)}=(L+mD)^2\ge96m^2.              \tag{3}
$$
Intersection numbers may be computed on a resolution. Both
classes are nef as pullbacks of hyperplanes.

## 3. Fixed curves in the least-root count

Discard curves outside the proper locus. On any remaining
fixed integral curve of $V$ the number of proper
primitive grids with the stated labeling and $x\le Y$ is
$O_C(Y^{1/3}\log(2Y))$. A curve not defined over $\mathbf Q$
contributes only its intersection with a distinct conjugate.
On a curve defined over $\mathbf Q$ pass to its normalization,
losing only finitely many points. For genus at least two use
Faltings' theorem. For genus one use the elliptic height bound
as in [the center estimate](salberger.md#1-the-exceptional-curves-of-degree-at-most-ten),
with height at most $Y^{7/2}$, giving a fixed power of $\log(2Y)$.

In genus zero we can assume a rational point, hence a
parametrization by relatively prime integer binary forms of
common degree $r$ without a common projective zero.
We have $r\ge6$ by the [phase argument](quartics.md).
At coprime inputs $(s,t)$ the gcd of the nine values is bounded
by a fixed constant. Indeed the ideal of the forms over
$\mathbf Q$ contains powers of both $s$ and $t$ by the absence
of base points, so clearing denominators gives this bound.
Writing $T=\max(|s|,|t|)$ and $f$ for the form representing
$x$, we have
$$
               0<|f(s,t)|\ll_C Y,\qquad T^r\ll_C Y^{7/2}.
$$
The latter uses compactness on the real unit square boundary
and the bound on the gcd.

Every zero of $f$ has multiplicity at most $r/2$. At a zero
of order $j$ choose an incident endpoint $z_i$ nonzero there.
Such an endpoint exists since otherwise all coordinates would
vanish. The product
$(z_i+\sqrt2 y_i)(z_i-\sqrt2 y_i)=-x^2$ shows that precisely
one of the two degree-$r$ factors vanishes there, to order $2j$.

In a dyadic interval $T_0\le T<2T_0$, use two slope charts as
in [the pair spacing bound](../three-squarefree-two/determinant.md#2-recovering-a-condition-at-the-omitted-primes).
For $T_0\ll_C Y^{1/r}$ there are $O_C(Y^{2/r})$ pairs.
Otherwise a slope must be near a real zero of multiplicity $j$,
within $O_C((Y/T_0^r)^{1/j})$. Distinct slopes have spacing
$\gg T_0^{-2}$ by the integer determinant. Hence each zero costs
$$
 O_C(1+T_0^2(Y/T_0^r)^{1/j})=O_C(1+Y^{2/r})
$$
since $r\ge2j$. Primitivity leaves only a common sign.
Summing the logarithmically many intervals proves the claim.
The separate [degree-six argument](sextics.md) improves the
fixed-curve bound to $O_C(Y^{1/4}\log(2Y))$.

## 4. The moving curves and the residual count

Apply [Salberger's Theorems 0.9(b) and 1.17](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12508)
to the fixed embedded graph, a geometrically integral projective
surface over $\mathbf Q$. The exceptional collection consists of
$O(B^{3/(2\sqrt\Delta)}\log B)$ geometrically integral curves
of bounded degree. The count off the curves is at most
$B^{3/\sqrt\Delta}\mathcal B(B)$.

Among curves of that bounded degree meeting our open set, only
finitely many can have $D\cdot C\le15$. Indeed the ratio map
has finite fibers on $x\ne0$ by (2), whose middle coefficient
is always nonzero. Thus on any such curve it is nonconstant.
A pencil of hyperplanes in the second factor gives gonality at
most $D\cdot C$ on the normalization. Infinitely many distinct
curves with this bound and bounded embedded degree would yield a
covering family, contradicting
[covering gonality 16](README.md#2-two-geometric-consequences).
More explicitly, the curves have only finitely many Hilbert
polynomials by the degree and genus bounds. In a positive-dimensional
family of distinct integral curves the union is dense in the surface,
and the degree against $D$ is constant in a connected flat family.
One can restrict to a curve in the parameter space and use a general
pencil on the second projection. The first projection is an
isomorphism over $x\ne0$, so the same family covers $V$.
The finitely many exceptions contribute the bound of §3.

All remaining curves have embedded degree at least $16m$.
Their total contribution is
$$
        O\!\left(B^{3/(2\sqrt\Delta)+2/(16m)}(\log B)^2\right).
$$
Finally $\sqrt\Delta\ge40\sqrt{96}$ and both
$$
 \frac{151}{2}\frac{3}{40\sqrt{96}}<\frac35,\qquad
 \frac{151}{2}\left(\frac{3}{80\sqrt{96}}+\frac2{640}\right)
        <\frac35 .
$$
Since $\mathcal B(B)=\mathcal B(Y)$ in our convention, the
arithmetic exceptions of §1 and the three graph contributions
together give the claimed bound.
