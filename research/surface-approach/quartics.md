# A rational family over the reals needs degree at least six

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $V\subset\mathbf P^8$ be the [surface of nine roots](README.md).
A nonconstant morphism $\mathbf P^1_{\mathbf R}\to V$ meeting
the proper locus has **even degree at least six**, measured by the
pullback of $\mathcal O_V(1)$. This small-degree statement has an
elementary proof independent of any classification of low-genus
curves. It suffices for [counting by the center](salberger.md).
Over the rationals a [critical-fiber argument](sextics.md)
raises the lower bound to eight.

Use relatively prime real homogeneous coordinate forms of degree $r$
on the source, without a common zero. Write $e$ for the center
root and $u_j,v_j$ for each opposite pair. Thus
$$
 u_j^2=e^2+D_j,\qquad v_j^2=e^2-D_j,\qquad
 (D_1,D_2,D_3,D_4)=(A,B,A+B,A-B).
$$
The form $e$ has no real projective zero, since at such a zero
$u_j^2+v_j^2=0$ would kill every coordinate. So $r$ is even.
Put $d_j=D_j/e^2$ and work on the complex parameter line with
conjugation on coefficients. Set
$$
 q_j=\frac{u_j+i v_j}{(1+i)e},\qquad
 \bar q_j=q_j^{-1},\qquad
 d_j=\frac{q_j^{-2}-q_j^2}{2i}.
$$
The zeros and poles of $q_j$ lie among the zeros of $e$,
with absolute orders bounded by the corresponding multiplicities.
Indeed both $q_j$ and its inverse have denominator $e$ up to a
constant. No $d_j$ is identically zero. At least one is nonconstant,
since otherwise all coordinate ratios to $e$ have constant squares.

## 1. Four nonconstant phase functions with distinct divisors up to sign

Here is a useful test. Take a nonconstant rational function $q$ of
the parameter, and suppose
$$
       d=c+a q^2+\bar a q^{-2},\qquad
       c\in\mathbf R,\quad a\in\mathbf C^\times.
$$
If both $1+d$ and $1-d$ are squares of rational functions over
$\mathbf C$, then $c=0$ and $|a|=1/2$. Indeed the quartics in $T$
$$
             \pm aT^4+(1\pm c)T^2\pm\bar a
$$
must both have a repeated root. Otherwise for one of them,
$T=q$ and $Y=q\sqrt{1\pm d}$ would give a nonconstant map from
the projective line to the smooth genus-one model of
$Y^2=\pm aT^4+(1\pm c)T^2\pm\bar a$, impossible by
Riemann–Hurwitz. Neither zero nor infinity is a root, so
$(1+c)^2=(1-c)^2=4|a|^2$, as claimed.

Every two of the four linear forms $A,B,A+B,A-B$ are independent
as formal linear forms, and in the linear expression of any third using them both coefficients
are nonzero. If one $d_j$ is constant, take it together with a
nonconstant $d_k$. Any third $d_l$ has the displayed form for
$q=q_k$ with nonzero constant term, a contradiction.

Suppose now two divisors $\operatorname{div}(q_j)$ agree up to sign.
The two functions are constant multiples of $q$ or $q^{-1}$ for
one nonconstant $q=q_j$. Those constants have absolute value one.
All four $d_k$ therefore have the form
$a_k q^2+\bar a_k q^{-2}$. None of the $a_k$ vanish, so
$|a_k|=1/2$ for all four by the test. But $a_3=a_1+a_2$ and
$a_4=a_1-a_2$, contradicting the parallelogram identity.

## 2. The four possible directions at degree four

A conjugate pair of zeros of $e$ contributes a pair of opposite
orders to each divisor. If there is only one pair, of multiplicity
at most two, there are at most two nonzero divisor choices up to
sign. This excludes $r=2$ and the repeated-root case for $r=4$.

In the remaining case $e$ has two simple conjugate pairs. Choose
one zero from each, say $a,b$, and put
$$
              T=\frac{t-a}{t-\bar a},\qquad
              U=\frac{t-b}{t-\bar b}.
$$
The orders at $a,b$ are in $\{-1,0,1\}$. Thus there are exactly
four possible nonzero divisor vectors up to sign. By §1 they all
occur, so up to constants and inversions the four $q_j$ are
$$
                            T,\quad U,\quad TU,\quad T/U.
$$
Consider the linear relation with nonzero coefficients among the
three offsets belonging to $T,U,TU$. At $t=a$ the middle term
is regular. The other two together have the form
$$
                 T^{-2}(c_1+c_2 U^{-2})+O(T^2)
                    \quad(c_1c_2\ne0).
$$
Regularity would force $c_1+c_2 U^{-2}$ to vanish to order at least
two there. Its derivative is nonzero because $U$ is a Möbius
function finite and nonzero at $a$. This excludes $r=4$ and
proves the assertion.
