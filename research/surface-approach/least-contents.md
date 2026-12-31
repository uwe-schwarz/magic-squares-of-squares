# Progression covers with the least root as height

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use [the same tuples of squarefree parts](contents.md) on $m$
selected progressions, $2\le m\le8$. Now count primitive proper
grids with **least root** at most $Y\ge3$, regardless of the center.
For a finite set $\mathcal S$ of allowed tuples write
$$
        d_m=96\cdot2^{m-1},\qquad
        \beta_m=\frac{647}{256}
           \max\left\{\frac{3}{\sqrt{d_m}},
                \frac{3}{2\sqrt{d_m}}+\frac1{24}\right\}.
$$
With $\mathcal B(Y)=\exp(O(\log Y/\log\log(3Y)))$, the count is
$$
 \boxed{N_{\min,\mathcal S}(Y)\ll
     Y^{1/4}\log(2Y)+|\mathcal S|\,Y^{\beta_m}\mathcal B(Y).}     \tag{1}
$$
The constants are uniform in the squarefree parts. For instance
$\beta_2<0.548$, $\beta_3<0.387$, $\beta_4<0.274$ and
$\beta_5<0.203$. These inequalities follow by squaring positive
quantities in the formula.

**Corollary.** If the product of the squarefree parts of any
five of the eight progression gcds is at most $Y^{1/24}$,
the total count is $O(Y^{1/4}\log(2Y))$. Indeed the number of
ordered tuples of product at most $Z$ is at most
$Z(1+\log Z)^4$ by summing over the first four factors.
There are boundedly many choices of progressions, and
$0.203+1/24<1/4$. This includes any grid with five primitive
progressions. It places no condition on the other three.

## 1. The graph of the ratios on a partial cover

Use the [integral lift](contents.md#1-integral-coordinates-for-the-selected-progressions)
to $W_\lambda$ and the [least-corner notation](least.md#1-a-height-bound-on-the-graph)
$x=a<z_2=b<z_1=c<z_3=d$. On the open set $x\ne0$ consider
the ratio map $Q$ of that note, composed with $W_\lambda\to V$.
Let $S_\lambda\subset W_\lambda\times\mathbf P^6$ be the
Zariski closure of its graph. As before, $L,D$ denote the
hyperplane classes from the two factors.

The [least-entry bound](../progression-descent/least-entry.md#3-comparing-the-large-corners)
gives $d\le Y^{7/2}$ and $d/b\ll\sqrt x$. For the latter use
(6) there with $r=c/d>1/\sqrt2$, $\beta>r$, $T\le x$.
It follows that
$$
       H(P_\lambda)\ll Y^{7/2},\qquad
       H(Q)\ll x^2d/b\ll Y^{5/2}.
$$
Here $P_\lambda$ is the integral lift including the cross
products. The second uses the common denominator $x^2$ and
the positive signs in the [real ratio bound](../three-squarefree-two/ratio-height.md#1-sign-products).
This time we use no arithmetic exceptional set.

For $k=128$ take the embedding of bidegree $(1,k)$.
As in [the graph calculation](least.md#2-why-the-second-projection-contributes-96),
$$
       B=C_0 Y^{7/2+5k/2}=C_0Y^{647/2},\qquad
       \Delta=(L+kD)^2\ge k^2 d_m                              \tag{2}
$$
are a height bound and the degree estimate, respectively.
Indeed the second projection has the same degree-six image
with generic degree $16\cdot 2^{m-1}$. All the embedded
$S_\lambda$ for fixed selected progressions are projectively
isomorphic over $\mathbf C$ by diagonal rescaling of the cross
products, preserving the projections to $V$ and to the ratio
surface. In particular the actual degrees and ambient dimensions
are fixed, as required for uniformity.

## 2. The three maps on a curve

Let $C$ be a geometrically integral curve in the graph meeting
the open set $x\ne0$. On its normalization, over $\mathbf C$, put
$$
                         p=w_1/w_3,\qquad q=w_2/w_3.
$$
These are nonzero rational functions. Use degree zero for a
constant function. We have the exact identity
$$
                     D\cdot C=\deg p+\deg q+\deg(p/q).         \tag{3}
$$
Indeed the coordinates in the second factor are linearly
equivalent to $1,p,q,p^{-1},q^{-1},p/q,q/p$. At a place with
orders $u,v$ of $p,q$, the maximum pole order is
$$
          \max(|u|,|v|,|u-v|)
                 =\tfrac12(|u|+|v|+|u-v|).
$$
The coordinate 1 means the maximum pole divisor computes the
degree without a further base divisor. Sum over the normalization
to get (3).

If one of the three functions is constant on $C$, all the
grids represented on this curve share one oriented quotient.
There are at most $\mathcal B(Y)$ such grids by the
[fixed-value argument with the least root](../three-squarefree-two/least.md#1-polynomial-size-suffices).
This applies whenever there is a grid to count, since its value
belongs to $\mathbf Q(\sqrt2)$. There are boundedly many choices
of signs above each grid, and a fixed graph point determines
its projected grid.

Suppose now all three functions are nonconstant and
$D\cdot C<48$. One of them has degree at most 15 by (3).
The map to the projected curve in $V$ is generically finite
and the three functions come from $V$. The corresponding
nonconstant function therefore has degree at most 15 on
the normalization of that projected curve.

For curves of **bounded embedded degree**, the possible images
in $V$ in this last case form a finite set, uniform in the
parameters $\lambda$. Indeed their degrees are bounded by the
embedded degree, using $L$ and the projection to $V$.
Infinitely many such images would give a covering family of
gonality at most 15 on $V$, contradicting
[covering gonality 16](README.md#2-two-geometric-consequences).
To see this, choose one of the three functions appearing
infinitely often. Take the graphs of its restrictions to the
projected curves in $V\times\mathbf P^1$. Their degrees in
the product embedding are bounded by the original bound plus 15.
There are finitely many Hilbert polynomials. A positive-dimensional
family in the closure of these graphs has general member integral,
meeting $x\ne0$, with degree between one and 15 over
$\mathbf P^1$. The graphs are contained in the graph closure of
the fixed function on $V$, so projection to $V$ is birational
on each such member. Their union projects densely to $V$.
This gives the prohibited family.

The resulting finite set of curves on $V$ costs
$O(Y^{1/4}\log(2Y))$ over all tuples together by the
[fixed-curve bound](sextics.md#3-consequence-for-fixed-curves).

## 3. Counting

Apply [Salberger, Theorems 0.9(b) and 1.17](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12508)
in (2). Off the collection of bounded-degree curves the cost
per tuple is $B^{3/\sqrt\Delta}\mathcal B(B)$.
For each of the $O(B^{3/(2\sqrt\Delta)}\log B)$ curves, either
§2 applies or the embedded degree is at least $48k$. In the
latter case the count is $O(B^{2/(48k)}\log B)$.
The constant-ratio case costs only $\mathcal B(Y)$ per curve
and the fixed images have already been counted together.
Using $(647/2)/k=647/256$ gives (1), since there are at most
$2^m$ choices of $\lambda$ per tuple.

For the unrestricted problem the
[arithmetic dichotomy and graph estimate](least.md) give the
exponent $3/5$.
