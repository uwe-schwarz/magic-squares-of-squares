# Using all eight progressions on one surface

**2026-12-31. AI-generated proposal for review.** First check the degree
and curve estimates below. If they hold, the proposed exponent for
counting by the center root drops from $3/8$ to $37/100$. The last
section isolates the case still needed to reach $11/30$ by this route.
Even a sharper count would leave the existence of an isolated square open.

Let $N(Y)$ count primitive magic squares of nine distinct positive integer
squares with center $e^2$ and $e\le Y$. The target is
$N(Y)=O(Y^{37/100})$ independently of the
[general height bound](../global-height/). On the [root surface](README.md)
the entries in coefficient order are $e^2+iA+jB$ for $i,j\in\{-1,0,1\}$.
For each row, column or diagonal $T$ in that order, write $G_T$ for
the gcd of its three roots and $s_T$ for the squarefree part of $G_T$.
Put $P=\prod_T G_T$. The two ranges of $P$ call for different uses of
the same eight triples.

## Small products and partial covers

If $P\le Y^{12/25}$, the three smallest $s_T$ have product at most
$P^{3/8}\le Y^{9/50}$ by geometric means. There are only $\binom83$
choices of lines and $O(Y^{9/50}(\log Y)^2)$ ordered triples of values.
Apply [equation (1) for three lines](contents.md) to the whole set of
tuples for each choice. The fixed curves are charged once per choice.
The larger exponent is
$$
             \frac3{16}+\frac9{50}=\frac{147}{400}<\frac{37}{100}.
$$
Here and below we allow a factor $Y^{o(1)}$ as in the
[original determinant estimate](salberger.md).

## Large products and the degree of the graph

For $P>Y^{12/25}$ keep the original point of $V$ and append all eight
projective triples $[u_T:v_T:w_T]$, each on the conic $u_T^2+w_T^2=2v_T^2$.
Take the closure of this graph in $\mathbf P^8\times(\mathbf P^2)^8$.
Embed it with degree eight in the first factor and degree one in each
other factor. The height of each triple is at most $\sqrt2 Y/G_T$.
Using primitive coordinates in each factor makes the product of heights
exact, since the full list of monomials has gcd one. Hence the embedded
height is bounded by
$$
                B=(\sqrt2 Y)^{16}/P\ \le\ 2^8Y^{388/25}.
$$
Use the right-hand side as the common cutoff. There is one graph for
all possible gcds.

On the resolution write $H$ for the pullback of the original hyperplane
and $F_T$ for the hyperplane of the triple. Check the base points using
the [local cone at each node](../global-descent/progression-cover.md#1-the-full-cover-and-its-half-hyperplane-bundle).
The three coordinates generate the maximal ideal at each of the 32
nodes of $T$. Blowing up the vertex removes their common vanishing
to order one and leaves their direction on the exceptional conic.
Different triples have disjoint base loci. Thus $F_T$ should equal $H$
minus the sum of those 32 exceptional curves. Each has square $-2$
and is orthogonal to $H$. With $H^2=64$ this gives
$$
        \Delta=\left(8H+\sum_T F_T\right)^2
              =64(16^2-8)=15872.
$$
The original factor recovers the point away from the nodes, so the
resolution maps birationally to the graph.

## Check the curves separately

Using [Salberger, Theorems 0.9(b) and 1.17](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12508)
as in [the surface estimate](salberger.md#2-the-determinant-estimate),
the exponent off the curves would be
$$
          \theta=\frac{3(388/25)}{\sqrt{15872}}<\frac{37}{100}.
$$
The theorem selects at most $Y^{\theta/2+o(1)}$ curves of bounded
embedded degree. If a curve is not defined over $\mathbf Q$, all its
rational points lie in its intersection with a distinct conjugate,
which has bounded size by Bézout. For the others, project to $V$.
Curves over nodes contain no proper grids. Images of degree at most 21
on $V$ belong to a [fixed finite set](contents.md#3-a-single-finite-set-of-exceptional-curves-on-the-base)
and together cost $O(Y^{1/4}\log(2Y))$ by the
[fixed-curve count](sextics.md#3-consequence-for-fixed-curves).
Every other relevant curve has embedded degree at least $8\cdot22=176$
from the first factor alone. Its other hyperplane degrees are nonnegative.
The combined exponent for these curves would therefore be
$$
              \theta/2+\frac{2(388/25)}{176}<\frac{37}{100}.
$$
All three exponents are strictly below $37/100$, leaving room to
absorb the subpower factors.

## Where the next improvement stalls

For a target of $11/30$, write $s_1\le\cdots\le s_8$ for the sorted
parts. The partial covers suffice when $s_1s_2s_3\le Y^{43/240}$,
since $3/16+43/240=11/30$. The graph calculation suffices when
$P\ge Y^{16-44\sqrt{248}/45}$. This leaves
$$
       s_1s_2s_3>Y^{43/240},\qquad
       Y^{43/90}<P<Y^{16-44\sqrt{248}/45}.
$$
At least six parts then exceed $Y^{43/720}$. Start by testing the
estimates at the balanced sizes $s_T=Y^{1/16+o(1)}$ and
$G_T=Y^{1/16+o(1)}$ on all eight lines. This comparison of exponents
does not assume the existence of a family of grids.

Changing the weights alone cannot reach $11/30$ here. Give the triples
positive integer weights $h_T$ and the roots a positive integer weight
$k$. Put $L=k+\sum_T h_T$ and $t=\sum_T h_T/L$. The predicted degree
is $64(L^2-\sum_T h_T^2)$ and the height bound is $Y^{L(1-t/16)+o(1)}$.
For each fixed choice of weights the exponent supplied off the curves
by the same height estimate is at least
$$
 \frac38\frac{1-t/16}{\sqrt{1-t^2/8}}
 \ \ge\ \frac38\sqrt{\frac{31}{32}}\ >\ \frac{11}{30}.
$$
The first bound uses $\sum_T h_T^2\ge (tL)^2/8$. For the second,
square both sides and use $(1-t/16)^2-(31/32)(1-t^2/8)=(2t-1)^2/32$.

**First open calculation.** In this balanced case, summing the
three-line estimate over all tuples costs $Y^{3/16+3/16+o(1)}$.
Can the [simultaneous conditions on the eight gcds](../progression-descent/reciprocity.md)
reduce the number of admissible triples of squarefree parts to
$Y^{43/240+o(1)}$ for at least one choice of three lines per grid?
This would save the missing $1/120$ in the exponent. A constant
proportion or a logarithmic saving would leave the exponent unchanged.
Record which restrictions on the other five lines survive projection
to the chosen three, even if they give no power saving.
