# A degree-six obstruction over the rationals

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

A nonconstant morphism $\mathbf P^1_{\mathbf Q}\to V$ whose image
meets the proper locus has degree at least **eight** in the root
coordinates. The [real argument](quartics.md) already gives even
degree at least six. To exclude six we use the field of definition
at a critical value, then compare two poles. No classification
of curves on the surface is needed.

## 1. The two axial phases would both have degree two

Assume degree six. Use the [four phase functions](quartics.md#1-four-nonconstant-phase-functions-with-distinct-divisors-up-to-sign)
$q_j=(u_j+i v_j)/((1+i)e)$ over $\mathbf Q(i)$, with offsets
$$
       d_1=A/e^2,\quad d_2=B/e^2,\quad
       d_3=d_1+d_2,\quad d_4=d_1-d_2,\qquad
       d_j=(q_j^{-2}-q_j^2)/(2i).
$$
Their degrees $k_j$ as maps from the complex parameter line
satisfy $1\le k_j\le3$. Indeed each is nonconstant and each
divisor is supported on the zeros of the sextic $e$, with
absolute orders bounded by the multiplicities in $e$.
Zeros and poles are paired by conjugation. In particular
$k_j$ is the sum of the absolute orders over one member of
each conjugate pair.

Suppose $k_1$ is odd. The fiber of $q_1$ above a complex unit
$\zeta$ with $\zeta^2=-i$ is invariant under conjugation of
the parameter, because $\bar q_1=1/q_1$ and
$\bar\zeta=1/\zeta$. With odd total multiplicity it contains
a real point $t_0$. There $e\ne0$ and $d_1=1$. For every real
parameter, $|d_j|\le1$ since $1\pm d_j$ are real squares.
Thus $d_2(t_0)=0$ and $d_3(t_0)=d_4(t_0)=1$.
Both $d_3$ and $d_4$ have zero derivative at this maximum,
so $d_2'(t_0)=0$.

Now $q_2(t_0)^4=1$, and the derivative of
$(q^{-2}-q^2)/(2i)$ with respect to $q$ is nonzero there.
Thus $t_0$ occurs at least twice in the fiber of $q_2$ over
one of $1,-1,i,-i$. This fiber is defined over $\mathbf Q(i)$.
But the real parameter $t_0$ is not rational, since
$(u_1(t_0)/e(t_0))^2=2$ and both forms have rational
coefficients. In particular $t_0$ is finite and, being real,
is not in $\mathbf Q(i)$. A distinct conjugate over $\mathbf Q(i)$
also occurs at least twice in this fiber. This contradicts
$k_2\le3$.

Interchanging the axes (and negating the last offset) gives
the same result for $k_2$. Both degrees must equal two.

## 2. The shortfall at a center zero forces degree four

Because $k_1=2<3$, some zero $\alpha$ of $e$ of multiplicity
$m\ge1$ has $|\operatorname{ord}_\alpha q_1|=m-g$ with
$g\ge1$. At most one phase has absolute order below $m$ there.
Indeed each such shortfall makes both associated roots vanish,
by the formulas for $q_j$ and its inverse. Two vanishing unnormalized
offsets $D_j=e^2d_j$ would force $A=B=0$ at $\alpha$, making all nine forms vanish.
Thus $q_2,q_3$ have absolute order $m$.

Choose $Q_j=q_j$ or $q_j^{-1}$ for $j=2,3$ so they both
have a pole at $\alpha$. Then
$$
          d_j=c_j(Q_j^2-Q_j^{-2}),\qquad c_j=\pm1/(2i).
$$
The order of $d_3-d_2=d_1$ is at least $-2m+2g$.
The inverse-square terms have order $2m$. Dividing by $Q_2^2$
gives
$$
                 (Q_3/Q_2)^2=c_2/c_3+O((t-\alpha)^{2g}).
$$
The quotient $R=Q_3/Q_2$ is nonconstant by the
[distinct-divisor argument](quartics.md#1-four-nonconstant-phase-functions-with-distinct-divisors-up-to-sign).
Its value at $\alpha$ is a fourth root of unity and the fiber
has multiplicity at least $2g$. The conjugate point $\bar\alpha$
is distinct and has **the same** value, since
$\bar R=R^{-1}$ and the value has modulus one. It too has
multiplicity at least $2g$. Therefore $\deg R\ge4g\ge4$.

On the other hand the common poles at $\alpha$ and the common
zeros at $\bar\alpha$ cancel, giving
$$
               \deg R\le k_3+k_2-2m\le3+2-2=3.
$$
This contradiction rules out degree six.

## 3. Consequence for fixed curves

On each fixed integral curve of $V$, the number of proper
primitive grids with least root at most $Y$ is
$O_C(Y^{1/4}\log(2Y))$. Use the
[binary-form count](least.md#3-fixed-curves-in-the-least-root-count)
with $r\ge8$ in genus zero. The positive-genus estimates there
are unchanged. This also bounds the number with center root
at most $Y$.
