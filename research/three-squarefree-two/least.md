# Counting by the least root, with no second cutoff

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $N_*(Y)$ count primitive septuples of positive integers with
$$
 x\le Y,\qquad 2y_i^2=x^2+z_i^2 \quad(1\le i\le3),
 \qquad z_1^2+z_2^2=x^2+z_3^2 ,
$$
where the four roots $x,z_1,z_2,z_3$ are pairwise distinct.
There is **no assumption on their order**. For $Y\ge3$,
$$
 \boxed{N_*(Y)\le Y^{5/8}\mathcal B(Y)},\qquad
 \mathcal B(Y)=\exp\!\left(O\!\left(
                 \frac{\log Y}{\log\log(3Y)}\right)\right).
$$
If every prime occurring just once in $x$ divides at least
one $z_i$, the exponent improves to $1/2$.

In a full grid the least entry is a corner in coefficient order.
The two missing midpoint roots are determined by the four corners
and every common prime of the seven roots divides both missing
roots. Thus the number of primitive grids with **least entry**
at most $M$ is at most $M^{5/16}\mathcal B(M)$, with no cutoff
on the center. The [ratio height](ratio-height.md) and
[graph of the ratios](../surface-approach/least.md) improve
this to $M^{3/10}\mathcal B(M)$ for full grids.
For comparison, bounding the **greatest entry**
by $M$ gives [the exponent $3/16$](../surface-approach/salberger.md).

## 1. Polynomial size suffices

The sorted four roots $a<b<c<d$ satisfy $a^2+d^2=b^2+c^2$,
since the greatest must pair with the least in the equal sums.
The other roots lie between these extremes.

* If $x=c$ or $d$, then $d<\sqrt2 x$.
* If $x=b$, then $d<d^2-c^2=b^2-a^2<x^2$.
* If $x=a$, use the [seven-root least-entry theorem](../progression-descent/least-entry.md)
  to get $d^2<x^7$. Its hypotheses involve just the three
  midpoints through $a$.

In all cases $d\le Y^{7/2}$. We retain the bound $x\le Y$ for
every finite-order calculation. Only the estimates for real
embeddings change.

For $w_i=(\pm z_i+\sqrt2 y_i)/x$ both $w_i$ and $w_i^{-1}$ are
at most $3Y^{7/2}$. The [arbitrary-corner argument](three-fifths.md#1-the-incident-estimates-at-any-corner)
therefore gives the same bound $\mathcal B(Y)$ for each fixed
individual, pair quotient and nonunit $w_iw_j/w_k^2$. Indeed
that argument uses just the septuple, and
$\mathcal B(Y^{7/2})=\mathcal B(Y)$ in the indicated big-O
convention. The number of unit translates for prescribed orders
is $O(\log(2Y))$. This also applies to the multiplier left after
removing a balanced generator in the pair congruence argument.

With $x=RX$, $A=\operatorname{rad}(R)$, $X=PF$ as in
[the triple-product count](five-eighths.md#1-choosing-the-product),
we thus retain, for each dyadic group of size $n$,
$$
       n\le\mathcal B(Y)\,A
            \bigl(X^{3/5}+X^{2/3}P^{-1/6}\bigr).
$$
Here $R$ contains the prime powers with exponent at least two,
and $F$ the simple primes of $x$ dividing some $z_i$.
In particular $AX^{5/8}\le Y^{5/8}$ still uses $Y$ itself.

## 2. The exceptional product and the fourth power

There is a subtlety in applying the
[fourth-power argument](five-eighths.md#2-fixing-all-but-a-fourth-power).
We no longer have a constant archimedean bound for
$h=w_1w_2w_3$. It suffices to exclude $h^2+h^{-2}=6$.
The cancellation in the [product identity](../progression-extension/three-whole.md#2-the-product-of-the-three-elements-is-never-a-unit)
does this for every order of the four corners. Explicitly, for
$S=w_1w_2$ and $V=w_1/w_2$ the equality would give
$$
 (S+S^{-1})(V+V^{-1})
     =6+h^2/S^2+S^2/h^2
     =(S+S^{-1})(h^2/S+S/h^2).
$$
Thus $w_1=h$ or $w_2=h$ by positivity, and the corresponding
$z_i=x$, which is excluded.

Hence for the denominator $L\mid x^3$ of $h$ the integer
$E=L^2(6-h^2-h^{-2})$ remains nonzero, now of absolute value
$Y^{O(1)}$. Likewise if $S=(a_0+b_0\sqrt2)/D$ in lowest terms,
$D\mid x^2$ and $0<a_0\le Y^{O(1)}$. The divisor bound for
$E$, the exponent count for $a_0$ on any prescribed prime
support in $x$ and the choice of $h$ for fixed orders
therefore still cost $\mathcal B(Y)$ each.

All other estimates in §§1–3 of the fourth-power argument use
only finite orders or the size of a factor of $x$. In particular
the imaginary quadratic generator there has norm $K\mid F$,
so its two coordinates are bounded by $\sqrt K$ independently
of $d$. We obtain the unchanged bound
$n\le\mathcal B(Y) A P\sqrt F$. For $P\le X^{1/4}$ use
$P\sqrt F=\sqrt{PX}\le X^{5/8}$, and for larger $P$ use §1.
When $P=1$ we have $A\sqrt F\le\sqrt x$. Summation proves both
claims.
