# An adjusted differential operator when lines 2 and 3 agree

**Proposed proof, AI-generated and unrefereed.**

Use the [partial side and diagonal hypotheses](README.md#1-the-three-patterns)
at one of the two largest coefficient corners
$x=p^kq^\ell$. The gcds on the two sides and diagonal are
$A=p^g,1,B=q^h$, where $0<g<k$, $0<h<\ell$. Assume agreement
of lines 2 and 3 and include the midpoint $2r_2^2=z_2^2+z_3^2$.

**Theorem.** Under these assumptions
$$
          \ell/h\ge2\cdot10^6\quad\Longrightarrow\quad B<2^{47}.
$$
**Corollary.** For a full grid of nine distinct positive squares
under these hypotheses, with natural logarithms and without
any lower bound on $\ell/h$ other than $\ell/h>1$,
$$
                         \boxed{\ln\ln x<56}.
$$
No integrality of either exponent ratio is assumed. The result
leaves individual solutions below these bounds open.

We use the [genus-three jet method](../diagonal-jets/quotient.md)
with derivatives in two variables. The scalar conditions use
only the diagonal prime. At the side prime each differentiation
could increase the pole by two. A zeroth-order correction
cancels the leading term there and reduces this cost to one.
The [packing and scalar volume lemmas](packed_levels.md)
give a common determinant estimate for all the independent
targets. All logs below are base two.

## 1. The coordinates and relative weights

Assume $H=\log B\ge47$ and put
$$
 t=(\log A)/H,\quad \omega=2\ell/h,\quad
 \eta=\frac{2k\log p}{2\ell\log q}.
$$
By the [sign argument](README.md#3-agreement-of-2-and-3),
$A^4<(100/41)B$. Thus
$$
             2.8/H<t<0.257,\qquad \omega\ge4\cdot10^6.
$$
In $K=\mathbf Q(\sqrt2)$ use the orientations from
[the unbalanced case](unbalanced.md#2-the-primitive-side-agrees-with-the-diagonal).
Concretely $w_i=(\pm z_i+\sqrt2 y_i)/x$ have norm $-1$ and
orders $(-k+g,-k,-k)$ and $(\ell,-\ell,-\ell+h)$ over $p,q$
respectively. Define
$$
 \begin{aligned}
 X&=w_3/w_2,\quad a=1/(w_2w_1),\quad b=w_1/w_2,\qquad
 D=ab=w_2^{-2},\\
 R&=X^2-1,\qquad C=1+X^2,\qquad
 E=2\sqrt2\,r_2/(xw_2),\qquad G=a^2-b^2 .
 \end{aligned}
$$
The first four entries in the following table have norm one.
All their other finite orders vanish except at conjugate places,
where orders reverse.
$$
 \begin{array}{c|rrrr}
   &X&a&b&D\\ \hline
   p&0&2k-g&g&2k\\
   q&h&0&2\ell&2\ell
 \end{array}                                                     \tag{1}
$$
The [corner bounds](../diagonal-series/README.md#1-two-ratios-supported-at-one-prime)
give $X+1/X<8$ and $|a^{\pm1}|,|b^{\pm1}|,|D^{\pm1}|<16$.
At $s=D$ we have
$$
 \begin{aligned}
 a^2+b^2 &=J(s)=R(1-s^2/X^2)+6s,\\
 G^2 &= J(s)^2-4s^2,\qquad E^2=C(1+s^2/X^2)-4s .
 \end{aligned}                                                    \tag{2}
$$
These follow by multiplying $w_i^2+w_i^{-2}=2+4z_i^2/x^2$
by $D$ and using the corner and midpoint equations. Also
$\bar G=-G/D^2$, $\bar E=E/D$. In particular $G,E$ are integral
off $p,q$. We have $G\ne0$ by (1) at $q$, and $E\ne0$.
At the indicated $p$-place $\operatorname{ord} R=2g$ by
(1)–(2). Thus $X$ is close to $\epsilon=\pm1$ to exact order
$2g$ there, and at its conjugate since $\bar X=1/X$.

We record the relative weight estimate
$$
                     |\eta-1|<0.0021.                         \tag{3}
$$
Apply the [biquadratic recurrence](mixed-jets.md#1-two-coordinates-with-separate-supports)
to the first equation of (2) with $s=ab$. The symmetric
coefficient matrix on $(u^2,uv,v^2)$ is
$$
        \begin{pmatrix}
          R&0&X^2\\0&-6X^2&0\\ X^2&0&-RX^2
        \end{pmatrix}.
$$
It is invertible since $X\ne0$ and $R^2+X^2>0$. The matrix
and adjugate have degrees at most six and row sums of absolute
polynomial coefficients below 100. Hence successive absolute
logarithmic heights $H_j$ starting at $b,a$ satisfy
$$
 |H_{j-1}+H_{j+1}-2H_j|
       \le 6\mathsf h(X)+\log 200 <4H
$$
by $\mathsf h(X)\le H/2+3$, including the cost of factoring
the binary quadratic. By (1),
$H_0=(\omega+t)H/2+e_0$ and
$H_1=(\eta\omega-t)H/2+e_1$ with $0\le e_j\le4$.
Nonnegativity at indices $\pm1000$ gives
$|H_1-H_0|\le H_0/1000+2H(1000+1)$, proving (3).

## 2. An arithmetic curve and four scalar labels

Fix $X$ at one embedding. Equations (2) for $G,E$ define
a connected degree-four cover of the $s$-line of genus three.
Indeed the two quadratics $J\pm2s$ have positive discriminant
and no common zero. The quadratic for $E$ has negative
discriminant since $X+1/X>2$. Thus the six simple branch
values are distinct, each of inertia two, proving the assertion
by Riemann–Hurwitz.

Write $Z_0,Z_\infty$ for the reduced fibers over zero and
infinity. For $L\ge3$ use the basis of $L Z_\infty$
$$
      s^j f,\qquad f=1,G,E,GE,\qquad
      0\le j\le L-w(f),\qquad w=0,2,1,3 .                    \tag{4}
$$
It is independent over the constants by the degree-four
description, and its size $d=4L-2$ is the Riemann–Roch
dimension. Any initial Taylor lists at distinct points of
total length at most $4L-5$ are independent, since the
remaining degree is above four.

Put $R'=X^{-2}-1$. Use the following ordered operators on (4),
starting with $\mathcal T_0$.
$$
            \mathcal T_j=GE\,d/ds-(L+j)R'sE .                  \tag{5}
$$
In the last term the function is multiplied by the indicated
factor. For $\lambda=\pm1$ let $c_{\lambda v}$ be the row (4)
after applying the first $v$ operators and evaluating at
$(D,G,\lambda E)$. The two points are distinct and $GE\ne0$
there, so these initial lists have the same spans as ordinary
Taylor lists by triangularity. The derivation $GE\,d/ds$
is polynomial in $s,G,E,X,X^{-1}$ by (2). In fact on $G,E$
it gives $E(J\,dJ/ds-4s)$ and $G(Cs/X^2-2)$ respectively.
The target rows are integral off $p,q$ at finite places.

On the scalar conic write
$$
     Y^2=1+M^2,\qquad z=M+Y,\qquad z^{-1}=Y-M .
$$
Choose a lift $\alpha^2=C$. The scalar targets
$P_\lambda=(X,\lambda\alpha)$ are paired with $c_{\lambda v}$.
Use two scalar labels $0_\delta$ at $M=0$ with $Y=\delta$
and two $\infty_\delta$ at infinity with $Y/M=\delta$,
for $\delta=\pm1$.

Use these charts on the arithmetic curve.
$$
 \begin{array}{c|ccccc}
       &m&u&G_*& E_*&\alpha_*\\ \hline
   0&X&s&G&E&\alpha\\
   \infty&1/X&1/s&-G/s^2&E/s&\alpha/X
 \end{array}
$$
They preserve (2), replacing $X,s,G,E$ by $m,u,G_*,E_*$.
In the second chart the coordinates evaluate to the conjugate
arithmetic coordinates for $\lambda=1$.

At the chosen $q$-place $E$ reduces to a sign $e$. For
each scalar label use the corresponding arithmetic end with
$$
               G_*(0)=m^2-1,\qquad E_*(0)=e\delta\alpha_* .
$$
Take the coefficient rows $J_j$ of (4) in powers of $u$ at
this point, in the regular frame given by multiplying by
$u^L$ at infinity only. These are lists at four distinct
points. At each place over $q$ and each lift, take $\delta$
to be the reduction of $\lambda\alpha_*$. This gives the
correct reduction for $\lambda E_*$ at either end. Indeed
$G_*/(m^2-1)$ reduces to one by (1)–(2).

At the two places of $p$ use the same charts, at points
with $G_*(0)=-(m^2-1)$ and the choice of $E_*(0)$ reducing
to the actual $\lambda E_*$ in the chart. The sign of $G_*$
follows from $G/R\equiv-1$ at the chosen $p$-place and from
the conjugate chart at the other.

Divide orders by $h$ at $q$ and by $2g$ at $p$. In these
scales $u$ at evaluation has order $\omega$ and
$\omega_p=k/g=\eta\omega/(2t)$ respectively. In both charts
the series of $G_*,E_*$ and of the framed basis have coefficient
orders at least $-4j$ at index $j$. Indeed normalize each
radicand in (2) by its constant square. The nonconstant
coefficients have orders at least $-4$, since $m$ has order
one at $q$ and $m^2-1$ has order one at $p$. The binomial
series has only powers of two in its denominators. These
bounds prove convergence at evaluation and the prescribed
signs select the actual roots.

## 3. Simultaneous interpolation

Put
$$
 \begin{aligned}
 J_0&=10^7,\qquad N=\lfloor J_0\omega\rfloor,\qquad
 \kappa=0.425,\qquad f_0=\kappa^2/8,\\
 L&=\lceil J_0(1+f_0)/2\rceil+10,\qquad d=4L-2.
 \end{aligned}
$$
Take the least even $n\ge N+2d$ and let $m_0=d(n+1)$.
Here $N\ge4\cdot10^{13}$, $d<2.046\cdot10^7$ and
$n/N<1.0000011$. Work over $F=K(\alpha)$, which is totally
real. Use a column of $d$ scalar Laurent polynomials in $z$
with exponents $-n/2,\ldots,n/2$, giving $m_0$ unknowns.

At each scalar label take each listed arithmetic row $J_j$
and require its scalar contraction to vanish to order
$$
                    a_j=\lceil N-j\omega\rceil
$$
when positive. At finite $z$ use the frame $z^{n/2}$ and
parameter $z-z_0$ at the label $z_0$. At infinity use
$z^{-n/2}$ and $1/z$. Only the scalar column varies. All
required $j$ are below $J_0$.

At each $P_\lambda$ add the coefficients of $w^k$ at
$z=z(P_\lambda)(1+w)$ of the contraction with $c_{\lambda v}$,
for every $v\ge0$ and
$$
             0\le k<r_v=\lfloor N(\kappa-4v/J_0)\rfloor .
$$
In §§3–6 let $k$ denote a Taylor index. These are the target
rows. The two targets and four labels are all distinct.

**All the rows are independent.** For any of these six scalar
points let $A_j$ be the constant row span for the conditions
at that point of length at least $j$. For $j=1+\lfloor Na\rfloor$
with $0\le a<1$, the number of constant rows is bounded by
$J_0(1-a)+2$ at each label and by
$J_0(\kappa-a)_+/4+1$ at each target. These are initial lists.

Use uniform $a$ for each point and couple the four label levels
to the targets using [the four-margin lemma](packed_levels.md#1-four-uniform-margins).
Indeed after scaling by $J_0$, the extra load has range length
at most $\kappa/2<2$. Thus the combined length is at most
$$
               J_0(2+\kappa^2/4)+10\le 4L-5 .
$$
The six spaces form a direct sum by §2.
For any constant row space $W$ of dimension $w$, intersect
with $W$ and average to obtain
$$
              \sum_{\text{points}}\sum_{j=1}^N
                    \dim(W\cap A_j)\le Nw .                    \tag{6}
$$

Now use the [dual differential and Wronskian argument](../diagonal-jets/interpolation.md#3-a-dual-differential-and-its-wronskian).
A nontrivial relation gives a nonzero vector differential in the
dual frames with principal coefficients at order $-j$ in $A_j$
at the six points. The constant rows at each order are
independent, so the principal parts in those frames cannot all
vanish. A change of regular frame or parameter preserves the
nested restrictions. In the smallest constant space $W$
of the differential, use a basis adapted at each point to the
nested intersections with $W$. Their dimensions bound the
sum of pole orders in that frame. Undoing the two pole frames
of the Laurent basis gains $nw$ in total, while differentiation
costs at most $w(w-1)/2$ per point. The Wronskian of the
$w$ independent coordinate differentials has total order
$-w(w+1)$, hence by (6)
$$
          nw\le Nw+3w(w-1)-w(w+1).
$$
This contradicts $n\ge N+2d$ and $1\le w\le d$.

Complete to a square nonsingular matrix with standard coordinate
rows. We bound its determinant directly at all places.

## 4. Clearing and estimates on the fixed rows

Use a common multiplier on the defining rows only. Put
$$
 C_0=2B\big|N_{K/\mathbf Q}(B^2R)\,N_{K/\mathbf Q}(B^2C)\big|,
       \qquad B_0=(4C_0)^{J_0+4} .
$$
The entries of $B_0 J_j$ are algebraic integers for
$j<J_0$ and at all real places
$$
       \log\|B_0 J_j\|_2,\ \log\|c_{\lambda v}\|_2
                        <20 J_0 H                              \tag{7}
$$
for the rows used.

To check this let $R_*=m^2-1,C_*=m^2+1$ in either chart.
Multiplication by $C_0$ clears $m,m^{-1},1/R_*,1/C_*$ since
$BX$ and $B/X$ are integral, and the norms are unchanged by
inversion of $X$. It also clears $\alpha$ since $B\alpha$
is integral. The initial factors $\alpha_*$ can thus use
$C_0^2$. The two normalized radicands in (2) are
$$
 (1+6u/R_*-u^2/m^2)^2-4u^2/R_*^2,\qquad
                   1-4u/C_*+u^2/m^2 .
$$
Their coefficients at index $j$ have degree $j$ in
$m^{-1},1/R_*,1/C_*$, with absolute coefficient sums below
100. The denominators of $\binom{1/2}{j}$ divide $4^j$. Multiplication of series adds their
indices, proving integrality after the stated clearing.
The scalar Taylor rows at the labels are integral since
$z_0$ is $0,\pm1$ when finite.

We have $C_0\le 2^{9H+28}$, and the generators are bounded
by $65B^4$ using their conjugates and the nonzero integer
norms. Thus each normalized root coefficient has magnitude
at most $(200\cdot65 B^4)^j$. Indeed sum over the ordered
compositions of $j$ and use $|\binom{1/2}{i}|\le1$.
Both initial factors have magnitude below 100.
Together with the multiplier these estimates give (7) for
the defining rows. For the target rows differentiate in
$s,G,E$ using §2. The derivatives have degree at most four
and coefficient sums below $2^{40}$ at $|X|,|X|^{-1}<8$.
The starting degree is at most $L+2$, and the degree remains
below $2J_0$ since $v<J_0/8$. Including the multiplication
term in (5), each step costs at most 70 bits of coefficient
sum. The three variables have magnitude below $2^{12}$ at
evaluation by (2) and the real bounds in §1. These estimates
cover the Euclidean norms in (7).

Let $\mathcal D_0\ne0$ denote the determinant after clearing.
Its rows are integral outside $p,q$. For the target rows use
$z(P_\lambda)^{\pm1}=\lambda\alpha\pm X$ and the integer
binomial coefficients of the Laurent powers at $1+w$.

## 5. The gain at finite places

**At the side prime.** We need no row subtraction here.
At the first end the operation (5) takes a power series
with coefficient orders at least $-4i-4j$ at index
$i$ to one with the same bound for $j+1$. A derivative costs
at most four units and the products have the bounds of §2.
At the second end start with $u^L$ times (4). If the current
entry is $u^{-L-j}V(u)$, direct calculation gives
$$
 u^{L+j+1}\mathcal T_j\big(u^{-L-j} V\big)
        = E_*\left(G_*\,dV/du-(L+j)\frac{G_*+R'}u V\right).
$$
Indeed $GE\,d/ds=G_*E_*u^{-1}d/du$ and $sE=E_*u^{-2}$.
Here $G_*(0)=-R'$, so the right side is a power series.
Its coefficient at index $i$ again has order at least
$-4i-4(j+1)$ provided $V$ had the analogous bound for $j$.
Thus at the two $p$-places the target row has orders at least
$$
                  -4v,\qquad -(L+v)\omega_p-4v.                \tag{8}
$$
Indeed $z(P_\lambda)$ and its inverse are integral there,
and $\omega_p>4$.

**At the diagonal prime.** At each place over $q$ we may
subtract local linear combinations of the defining rows from
each target row. After these operations its order is at least
$$
 \begin{array}{ll}
       N-4J_0-k-v\omega &\text{at the first end},\\
       N-4J_0-n/2-(L+2v)\omega &\text{at the second end}.
 \end{array}                                                     \tag{9}
$$

To see this use the list matched in §2. For index $j$ the
scalar row of the Laurent basis at the target, contracted
against $J_j$, can be expanded about the corresponding
scalar label, removing every coefficient of index below
$\max(0,a_j)$ using the defining rows. Their common
multiplier can be divided out locally. The scalar parameter
at the target has order one by $2M=z-1/z$.

At a finite nonzero label the coefficient of $w^k$ can lose
at most $k$ of this order, with no loss from the frame since
$z(P_\lambda)$ is a unit. At $z=0,\infty$ it preserves each
regularized power, with cost $n/2$ from undoing the frame.
All binomial coefficients here are integers. The Taylor
coefficient $J_j$ itself costs at most $4j$ by §2. Hence
the contribution after including $u^j$ uses
$$
       j(\omega-4)+\max(0,a_j)\ge N-4J_0 .
$$
This holds also for $j\ge J_0$ since $N/\omega\le J_0$.

Each Euler derivative $u\,d/du$ multiplies the coefficient of
$u^i$ by $i$. Its multiplier in (5) is $G_*E_*/u$ at the first
end and $G_*E_*/u^2$ at the second. The multiplication
term uses $R'sE$, whose orders are at least $\omega-2$
and $-2\omega$ respectively. All Euler derivatives of
these multipliers have the same lower bounds by the series
estimates of §2, allowing order $-\omega$ for $G_*E_*/u$
and $-2\omega$ for $G_*E_*/u^2$. Iterating proves (9).

Write $\langle\ \rangle$ for the mean over the real embeddings
of $F$, and put
$$
       \mathcal L=\frac{\langle\log|\mathcal D_0|\rangle}
                          {2J_0 N^2}.
$$
Over each of $p,q$ the two places of $K$ each have
weight $1/2$ in the product formula divided by the field
degree, including after passage to $F$. For each target
sum (8) and (9) with weights $2tH,H$ respectively, before
this factor of $1/2$. Dividing by $NH$ gives the lower bound
$$
 2-\frac n{2N}-\frac kN
    -\big(L+3v+\eta(L+v)\big)\frac\omega N-\frac{8J_0+16tv}N
 \ \ge\ 0.476-\frac kN-\frac{4v}{J_0}.
$$
Indeed $0.5-f_0=0.477421875$. Use (3),
$(L+v)/J_0<0.618$, $\omega/N\le(1+1/N)/J_0$ and
$2L/J_0\le1+f_0+22/J_0$.

All other rows are integral at these places. There are two
equal target triangles, so
$$
 \begin{aligned}
 \mathcal L
 &\ge\frac{H}{2J_0N}
     \sum_{v\ge0}\sum_{0\le k<r_v}
           \left(0.476-\frac kN-\frac{4v}{J_0}\right)\\
 &>\frac{H f_0}{2}\left(0.47599-\frac{2\kappa}{3}\right)
   >0.002174 H .
 \end{aligned}                                                    \tag{10}
$$
In coordinates $w=4v/J_0$ and $b=k/N$ the summand is
positive and decreasing on $w+b\le\kappa$. The lower-left
rectangles cover $w+b\le\kappa-1/N$ in the nonnegative
quadrant. Integration gives the second line, with the change
of $0.476$ to $0.47599$ covering the strip of width $1/N$.

## 6. The real determinant

Use the [weighted scalar rows](packed_levels.md#2-weighted-scalar-rows).
Multiply every column of scalar exponent $j-n/2$ by
$\sqrt{\binom nj}$. For each fixed underlying row on the
arithmetic curve, subtract from its scalar Taylor rows their
projections on preceding rows of that same list. This does
not change the new determinant, so we may use the residual
norms in Hadamard's inequality.

Let
$$
 h_2(b)=-b\log b-(1-b)\log(1-b),\qquad
 I(z)=\int_0^z(z-b)h_2(b)\,db,\qquad 0\log0=0 .
$$
For order $k$ write $b=k/N$. Apart from the underlying row
(7), the mean log norms divided by $N$ are bounded above
by the following functions, with an error below $0.00006$
per row.
$$
 \begin{array}{c|c}
  \text{scalar point}&\text{cost}\\ \hline
  M=0 & h_2(b)/2+1/2-b\\
  M=\infty & h_2(b)/2\\
  P_\lambda & h_2(b)/2+2.5(1/2-b)
 \end{array}                                                     \tag{11}
$$
At the target the geometric mean of $2|\alpha|$ is
$2\sqrt{X+1/X}<2^{2.5}$, and $k<n/2$.
For the binomial factors use
$$
 n h_2(j/n)-\log(n+1)\le\log\binom nj\le n h_2(j/n)
$$
from the modal probability in the binomial distribution
of parameter $j/n$. The increment from $Nh_2(k/N)$ to
$nh_2(k/n)$ is at most $(n-N)\log(4n)$ by integrating
$\log(x/(x-k))$. Dividing by $N$ proves the stated error
since $n-N\le2d+1$ and $N\ge4\cdot10^{13}$.

At each scalar point count the number of constant rows using
order $k$. Dividing by $J_0$, the profiles
$1-b$ at each label and $(\kappa-b)_+/4$ at each target have
absolute error less than $0.000001$. Indeed use the ceiling
of $(N-k)/\omega$ for the labels, and count integers
$0\le v\le J_0(\kappa-(k+1)/N)/4$ for each target.
Integration of the profiles over $[0,1]$ with multiplicities
$4,2$ gives $2(1+f_0)$. Since
$m_0/(2J_0N)<1+f_0+0.000004$, the fraction of added
coordinate rows on the scale $2J_0N$ is below $0.00001$.

The column scaling adds $(d/2)\sum_{j=0}^n\log\binom nj$
bits before normalization. Using the lower binomial estimate
and $\int_0^1 h_2(b)\,db=1/(2\ln2)$, its normalized gain
is at least $(1+f_0)/(4\ln2)-10^{-8}$, where $\ln$ is natural.
Combining (11) and the profiles gives
$$
 \begin{aligned}
 \mathcal L
 &\le I(1)+1/12-\frac{1+f_0}{4\ln2}
         +\frac18 I(\kappa)+2.5 f_0(1/2-\kappa/3)
              +0.0002+0.000006H\\
 &< 0.10156+0.000006H .
 \end{aligned}                                                    \tag{12}
$$
For explicit rounding, the profiles and (11) have magnitudes
below two and product variations below ten. Thus replacing
sums divided by $N$ with integrals costs below $100/N$.
The count errors contribute below $6\cdot10^{-6}$, the
coordinate rows cost at most $n/2$ bits each, and (7)
costs below $0.000006H$ after normalization. The allowance
of $0.0002$ covers these rounding errors and the scalar
binomial errors. For the numerical evaluation use
$I(1)=1/(4\ln2)$ and, for $a=1-z$,
$$
  (\ln 2)I(z)=\frac{5(z^3+a^3)}{36}+\frac19-\frac a4
                   -\frac{z^3\ln z+a^3\ln a}{6}.
$$

Now (10) and (12) imply $0.002168H<0.10156$, contrary to
$H\ge47$. This proves the theorem.

## 7. A uniform height bound

Use natural logarithms for the remainder and put $T=\ln x$,
$m=\ell/h$. For $m<1024$ the [bounded case](../mixed-bounded-iii/)
gives $\ln T<20$. For $1024\le m<2\cdot10^6$ use
$B<2^{480}$ from the [unbalanced estimate](unbalanced.md#2-the-primitive-side-agrees-with-the-diagonal).
The norm bound $x<101 A B^{3m}$ in
[§1 of the bounded case](../mixed-bounded-iii/#1-the-cost-at-the-side-prime)
uses only the identities and local orders. Indeed
$b^2-R=6D-RD^2/X^2-a^2$ has exact order $2k$ over $p$
by (1)–(2) since $p\nmid6$, and the other orders over
$p,q$ are $-2g,0,-4\ell$. Both real absolute values are
below 101 by $|b|<6$ from the corner bounds. This gives
the stated norm bound for all $m$. In this middle range
$A<B$, so $T<\ln101+(3m+1)480\ln2<2.1\cdot10^9<e^{22}$.

Suppose now $m\ge2\cdot10^6$. By the theorem and the sign
argument
$$
             2^9<0.41\cdot7^4<B<2^{47},\qquad A<4400,
             \qquad g\le4 .
$$
For this actual $B$ repeat the estimate of §1 using $H=\log_2 B>9$,
$t=\ln A/\ln B<0.29$ and $6\mathsf h(X)+\log_2 200<6H$
in base two. Thus
$$
 |\eta-1|\le
  \frac{(\omega+t+8/H)/1000+6\cdot1001+2t+8/H}{\omega}
      <0.003,\qquad
 \frac T{(2k-2g)\ln p}
     =\frac{1+\eta}{2(\eta-2t/\omega)}<1.002 .
$$

Write $\xi=3+2\sqrt2$. For $i=p,q$ take the positive
norm-one generator $\pi_i$ from
[the unit decomposition](../asymmetric-sides/direct-height.md),
with orders $1,-1$ at the chosen and conjugate places
respectively and with $1<\pi_i<\xi$. By (1),
$$
 b=\pi_p^g\pi_q^{2\ell}\xi^z,\qquad |z|<g+2\ell+2.
$$
This bound follows from $1/6<b<6$. Put
$$
   \gamma=\pi_p^{2g}/R,\qquad
   \Lambda=\gamma\pi_q^{4\ell}\xi^{2z}-1=(b^2-R)/R .
$$
The exact order at the chosen $p$-place is $2k-2g$ as
above. The three exponents have absolute values below $5T$.
The absolute logarithmic heights, now with natural logs, satisfy
$$
 \begin{aligned}
 \mathsf h(\gamma)&\le \ln A+g\ln\xi+\ln B+\ln8+\ln2<52,\\
 \mathsf h(\pi_q)&\le(\ln B+\ln\xi)/2<18,\qquad
 \mathsf h(\xi)<0.89 .
 \end{aligned}
$$
Indeed $2\mathsf h(X)\le\ln B+\ln8$ by its denominator,
and $\mathsf h(\pi_i)=(\ln i+\ln\pi_i)/2$.

Use the [three-factor estimate](../asymmetric-sides/direct-height.md#3-the-logarithm-estimate)
at the chosen $p$-place with the same degree, ramification
index and residue norm $p$. As $p\le A<4400$ this gives
$$
 \frac T{\ln(5T)}
 \le 1.002\cdot6\cdot10^{16}
       \frac{4400}{\ln4400}\,52\cdot18\cdot0.89
 <2.7\cdot10^{22}<\frac{e^{56}}{56+\ln5}.
$$
Monotonicity proves the corollary.

## Reproduction

The [exact check](agreement_23_large.py) verifies the numerical
margins using rational bounds on the logarithms. It also checks
the pole correction on sample Laurent series at infinity. Run with
standard Python and assertions enabled.

~~~sh
python3 -B agreement_23_large.py
~~~
