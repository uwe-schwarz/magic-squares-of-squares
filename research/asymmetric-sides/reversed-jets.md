# Four target points for two partial sides

**Proposed proof, AI-generated and unrefereed.**

Use the [seven-root hypotheses](README.md) with two changes, both
powers strictly partial. With
$$
 \rho=2k/g-1,\qquad \sigma=2\ell/h-1,\qquad A=p^g,\quad B=q^h,
$$
we claim
$$
           \boxed{\min(\rho,\sigma)\ge10^{10}
                   \quad\Longrightarrow\quad AB<2^{29}.}           \tag{1}
$$
In particular this estimate uses no additional midpoints. The
complementary [original lower bound](two-change-product.md) by
itself excludes products only up to $2^{28}$. The
[refined estimates](reversed-threshold.md) and
[extended finite check](two-change-interval.md) together
exclude the entire range $\min(\rho,\sigma)\ge32768$.

The [optional arithmetic checks](reversed_jets.gp) cover the reversal,
level counts, Gram determinants and numerical margins.

The key extra evaluations come from $s\mapsto1/(X^2s)$ on a
fixed genus-one curve, paired with $M\mapsto1/M$ on a conic.
We use the [Wronskian interpolation method](../diagonal-jets/interpolation.md).
A square determinant permits different gains at each Taylor
coefficient. We estimate its volume using binomial weights.

## 1. Amounts at the two primes

Use base-two logarithms throughout. Let
$$
 H=\log(AB),\quad P=\rho\log A,\quad Q=\sigma\log B,\quad
 S=1/\rho+1/\sigma,\quad (\omega_p,\omega_q)=(\rho,\sigma).
$$
We can assume $H\ge29$. The [two-change equation](README.md#1-separating-the-two-supports)
has the form
$$
       C(u^2+v^2)=1+6Xuv+X^2u^2v^2,\qquad C=1+X^2 .
$$
Here $X=w_1/w_2,\ u=1/(w_1w_3),\ v=w_2/w_3$. At the
chosen places above $p,q$, divide orders by $g,h$ respectively.
In this convention $(X,u,v)$ have orders $(1,\rho,0)$ and
$(1,0,\sigma)$. At conjugate places they have the opposite
orders, and all three are units elsewhere. They are of norm one.
Choose signs of $w_1,w_2$ so that $v$ reduces to one at the first
place and $u$ at the second. These signs preserve the equation
and orders. At either real embedding $|u|^{\pm1},|v|^{\pm1}<8$
and $|X+1/X|<6$ by the [ratio bounds](two-change-product.md).

We will use
$$
                        S(P+Q)<2.00005 H .                       \tag{2}
$$
Indeed, the height recurrence in [the numerical argument](numerical.md#2-a-one-sided-height-recurrence)
with $m=10^5$ gives
$$
 Q\le(1+1/m)(P+3)+(m+1)(H+7)
$$
and the reverse inequality with $P,Q$ exchanged. Since
$P+Q\ge10^{10}H$, this gives $|P-Q|<0.000023(P+Q)$,
hence $\max(P/Q,Q/P)<1.00005$ and (2).

## 2. A curve, its eight lists, and the reversal

Work over $F=\mathbf Q(\sqrt2,\alpha)$, where $\alpha^2=C$.
All embeddings are real. Hold $X$ fixed. The curve over $s$ is
$$
 UV=s,\quad C(U^2+V^2)=1+6Xs+X^2s^2,\quad
 C(U\pm V)^2=1+2(3X\pm C)s+X^2s^2.                            \tag{3}
$$
The two quadratics in the last expression have no common
zero and are separable. Indeed $X+1/X$ cannot be $\pm2$ by
its finite orders, or $\pm4$ since $\sqrt3\notin\mathbf Q(\sqrt2)$.
Thus adjoining their two square roots gives a degree-four
cover with four branch points, each with two simple ramifications.
Its smooth projective model has genus one by Riemann–Hurwitz.
Write $E_0,E_\infty$ for the reduced fibers, each of size four.

For a positive integer $L$ use a column $c$ with entries
$$
 s^j f,\qquad -L\le j\le L-b(f),\qquad
 f=1,U,V,U^2-V^2,\quad b(f)=0,1,1,2
$$
respectively. This is a basis for the divisor $L(E_0+E_\infty)$.
The four functions are independent over $F(s)$ by the two radicals.
The count $d=8L$ is the Riemann–Roch dimension. Arbitrary initial
lists of Taylor coefficients of $c$ at distinct points of combined
length at most $d-1$ are independent, since the remaining degree
is positive. We regard evaluations and Taylor coefficients as rows
when acting on columns of scalar functions.

Use the scalar conic $E^2=1+M^2$ with parameter $z=E+M$,
$z^{-1}=E-M$. Its four labels are $0_\delta$ at $M=0$
with $E=\delta$ and $\infty_\delta$ at $M=\infty$ with
$E/M=\delta$, for $\delta=\pm1$.
For each label $x_0$ and $i=p,q$ form a list $J_{x_0 i j}$
of the coefficients of $r^L c$ in powers $r^j$, starting at
$j=0$. The following table specifies $r$ and the point on (3).

| Label | $r$ | Coordinates | $p$ | $q$ |
|---|---|---|---|---|
| $0_\delta$ | $s$ | $(U,V)$ | $(0,\delta/\alpha)$ | $(\delta/\alpha,0)$ |
| $\infty_\delta$ | $1/s$ | $(U/s,V/s)$ | $(\delta X/\alpha,0)$ | $(0,\delta X/\alpha)$ |

Our four target pairs consist of a scalar point $P$ and a point
$R$ on (3). For $\lambda=\pm1$ take
$$
 \begin{array}{c|c}
       P=(M,E) & R=(U,V)\\ \hline
       (X,\lambda\alpha)&(\lambda u,\lambda v)\\
       (1/X,\lambda\alpha/X)&
                    (\lambda/(Xu),\lambda/(Xv)).
 \end{array}                                                     \tag{4}
$$
In the second line $s=1/(X^2uv)$ and (3) follows on dividing
the first equation of §1 by $(Xuv)^2$. All four scalar points
are distinct and avoid the labels. All four points on (3) are
distinct and off the two fibers. Indeed their $s$ values have
opposite orders between the two lines.

**Matching.** At every place of $F$ above $i$ use the label of
reduction of $P$. The corresponding $r$ at $R$ has normalized
order $\Omega_i=\omega_i$ in the first line and $\omega_i+2$
in the second. The series of the indicated list converges to
$r^L c(R)$. To see this, when $X$ has a zero in the first line,
the nonzero coordinate modulo $i$ is $\lambda v$ over $p$ or
$\lambda u$ over $q$, and $\delta$ is the reduction of
$\lambda\alpha$. When $X$ has a pole the nonzero framed
coordinate is $\lambda/v$ or $\lambda/u$, respectively,
and $\delta$ is the reduction of $\lambda\alpha/X$.
For the second line at a zero of $X$ the framed coordinates
are $(\lambda Xv,\lambda Xu)$. Divide them by $X$ before
reducing, with $\delta$ the reduction of $\lambda\alpha$.
At a pole of $X$ multiply the unframed coordinates by $X$
before reducing, with $\delta$ the reduction of $\lambda\alpha/X$.
These tests agree with the table in all cases.

More explicitly the two series for $U\pm V$ or $(U\pm V)/s$
are their tabulated initial values times
$$
   \sqrt{1+2(3X^{\pm1}\pm(1+X^{\pm2}))r+X^{\pm2}r^2}.
$$
Here the exponents are positive at zero and negative at infinity,
and the sign before the parenthesis is the sign in $U\pm V$.
The square root has constant term one and dyadic coefficients.
Both initial values have nonnegative normalized order and
every coefficient of index $j$ has order at least $-2j$.
This also holds for $J_{x_0 i j}$ by multiplication. As
$\Omega_i>2$ the expansions converge and the sign tests select
the asserted roots.

For target derivatives on (3) use
$$
 \Delta=C(U^2-V^2)s\,d/ds,\qquad
 \Delta(U\pm V)=(U\mp V)s(3X\pm C+X^2s).
$$
This is regular and nonzero at each target. Indeed $u^2=v^2$
is impossible by the orders. Thus initial rows
$c_{R,l}=(\Delta^l c)(R)$ have the same independence property
as ordinary Taylor rows by triangularity.

## 3. Scalar conditions and independent evaluations

Put
$$
 \begin{gathered}
  N=2\lfloor 10^7/(2S)\rfloor,\quad D=NS,\quad
  \kappa=19/50,\quad f_0=\kappa^2/4=0.0361,\quad
  L=\lceil(1+f_0)D/4\rceil+8,\\
  d=8L,\quad n=N+4d,\quad t=n/2,\qquad m=d(n+1).
 \end{gathered}
$$
In particular $9999999<D\le10^7$ and $N>4\cdot10^{16}$.
Consider a column of $d$ scalar Laurent polynomials in $z$
with exponents $-t,\ldots,t$, giving $m$ scalar unknowns.
Form the following rows of linear forms.

* At each label take each list row $J_{x_0 i j}$ with
  $a_{ij}=\lceil N-j\omega_i\rceil>0$. Apply it to the column
  and take the scalar Taylor coefficients of orders $0$ through
  $a_{ij}-1$ in the regular frame. At $z=\pm1,0$ multiply by
  $z^t$ and expand in $z-z(x_0)$. At $z=\infty$ multiply by
  $z^{-t}$ and use $1/z$.
* For each pair (4) and $l\ge0$ take
  $r_l=\lfloor\kappa N-4l/S\rfloor$ if positive, zero otherwise.
  Apply $c_{R,l}$ to the column and take the coefficients
  of $y^k$, $0\le k<r_l$, at $z=z(P)(1+y)$. These are the
  target rows.

**Independence.** For any of these eight scalar points $x_0$ let
$A_{x_0,k}$ be the span of the constant rows on (3) occurring
there with required length at least $k$. For every constant row
space $W$ of dimension $w$ we claim
$$
          \sum_{x_0}\sum_{k=1}^N \dim(W\cap A_{x_0,k})\le Nw .    \tag{5}
$$
Here is an explicit coupling proof. Select a uniform $y$ on
$[0,1]$ for each point, dependent as described below, and take
$k=1+\lfloor Ny\rfloor$. Ignore events of measure zero. A
label uses at most $D(1-y)+2+S$ rows, a target at most
$D(\kappa-y)_+/4+1$. For the four targets use
$$
             a,\quad \{\kappa-a\},\quad
                    \{a-\kappa\},\quad\{2\kappa-a\},
$$
where $a$ is uniform and braces denote fractional part.
The sum of their four positive parts $(\kappa-y)_+$ is $\kappa$
if $a<2\kappa$ and zero otherwise.

For the labels we need four uniform variables whose sum
compensates this load. Put $b=\kappa/4$,
$R_0=b\{a+1-2\kappa\}$ and $S_0=ba$. Both are uniform
on $[0,b]$, and
$$
      R_0-S_0=b\,\mathbf{1}_{\{a<2\kappa\}}-2f_0.
$$
Write each of $R_0-b/2$ and $b/2-S_0$ as the sum of two
centered uniforms on $[-1/2,1/2]$. To do this, take two unit
vectors in three-space whose sum has length $b$. Project a
uniform point of the sphere of radius $1/2$ onto them. Each
projection is uniform on the required interval by the area of
spherical zones, and the sum is uniform on $[-b/2,b/2]$.
To prescribe this sum sample the corresponding latitude with
uniform angular measure. This preserves the joint law with $a$.
Adding $1/2$ to each of the four projections supplies four
uniform label variables with sum $2+R_0-S_0$. Thus the combined
length of label and target lists is at most
$$
           (2+2f_0)D+12+4S < d .
$$
Thus the eight initial spaces form a direct sum by §2.
Intersect with $W$ and average to obtain (5).

For completeness apply the
[dual differential argument](../diagonal-jets/interpolation.md#3-a-dual-differential-and-its-wronskian)
on the scalar projective line. A nontrivial relation gives a
nonzero vector differential. At each point its coefficient of
order $-k$ in the dual frame lies in $A_{x_0,k}$, and it has
no other poles. This follows by the residue pairing as in that
argument. The prescribed parts cannot all vanish since the
constant rows at each point are independent. Changing a frame
by a unit mixes a coefficient only with higher pole orders,
whose spaces are nested inside its space.

Let $W$ be the smallest constant space containing this differential.
The Wronskian of its $w$ independent coordinate differentials
has total order $-w(w+1)$. At each point use a basis adapted to the
nested intersections with $W$. Their dimensions sum to the
bound on pole orders before differentiation. Undoing the frames
gives $tw$ at each of $0,\infty$ in $z$ and differentiation costs
at most $w(w-1)/2$ at each of the eight points. Thus (5) gives
$$
          nw\le Nw+4w(w-1)-w(w+1),
$$
impossible since $n=N+4d$ and $1\le w\le d$.
This proves independence. Complete the matrix to a square
nonsingular one with standard coordinate rows.

## 4. Finite places of the determinant

Multiply every defining row at a label by
$$
             B_0=2^{2J+6}(AB)^{2J+6}(AB\alpha)^2,
                         \qquad J=10^7 .
$$
This makes it integral. Indeed all indices $j<J$.
In the series of §2 the root coefficient through index $j$
uses powers of $X$ between $-2j$ and $2j$ and denominator
dividing $4^j$ by the binomial series. The initial factors use
at most two powers of $1/\alpha$ and two more powers of $X$.
Taking half-sums costs at most another factor four.
Both $AB X$ and $AB/X$ are integral. The scalar Taylor
coefficients in the regular frames are integers.
Even at 2 the curve derivative needs no division, since
$$
 \Delta U=s((3X+X^2s)U-CV),\qquad
 \Delta V=s(CU-(3X+X^2s)V).
$$
Target rows are integral outside $p,q$ by the polynomial
derivation, since $z(P)$ and $1/z(P)$ are integral there.
Write $\mathcal D$ for the resulting nonzero determinant.

At a place over $i$ we may subtract arbitrary local linear
combinations of the defining rows from a target row. We claim
that after these subtractions the normalized order of a
target row indexed by $(l,k)$ is at least
$$
  N-2J-2l-L\Omega_i
     -\begin{cases}
           k& M(P)\text{ has a zero},\\
           t+2l\Omega_i& M(P)\text{ has a pole}.
       \end{cases}                                             \tag{6}
$$
To verify this, use $r$ at the matched list in §2. In the
coordinate $r$,
$$
             \Delta=\pm C(U^2-V^2)r\,d/dr .
$$
After multiplication by $r^L$, the evaluation of
$\Delta^l c$ is a linear combination of the evaluations
$(r\,d/dr)^j(r^L c)$, $0\le j\le l$. The coefficients have
orders at least $-2l$ at a zero of $M(P)$ and
$-2l-2l\Omega_i$ at a pole. Indeed the multiplier and each
of its logarithmic derivatives have these bounds for $l=1$,
by the same convergent series, allowing $r^{-2}$ at infinity
and order $-2$ for $C$. Each differentiation adds at most
one such factor.

The logarithmic derivatives of $r^L c$ multiply its list
coefficients of index $j$ by integer powers of $j$. For any
such coefficient the scalar row, modulo the defining rows,
has order at least $\max(0,a_{ij})-k$ at a zero and
$\max(0,a_{ij})-t$ at a pole, before the cost of the list
coefficient itself. In fact the local parameter $z\mp1$ has
order one at a zero, and $z$ or $1/z$ has order one at a pole.
Extracting the coefficient of $y^k$ at $z(P)(1+y)$ can lower
the order by $k$ at a zero. At a pole it preserves the power
of the parameter and undoing the frame costs $t$.
All expansions here have integral binomial coefficients.
Using the order bound $-2j$ for the list and
$$
         j(\Omega_i-2)+\max(0,a_{ij})\ge N-2J
$$
also for $j\ge J$ proves (6).

Write $\langle\ \rangle$ for the mean over the real embeddings
of $F$. Above each of $p,q$, both places of $\mathbf Q(\sqrt2)$
have weight $1/2$ when the product formula is divided by
$[F:\mathbf Q]$. This is true after further extension and with
orders restricting to the original ones. There is one zero and
one pole of $M(P)$ in each pair. Consequently (6) gives
$$
 \frac{\langle\log|\mathcal D|\rangle}{2D N^2}
 \ \ge\ \frac{H}{4D N}
    \sum_{P,l,k} \left(0.46384-\frac{4l}{D}-\frac{k}{N}\right)
 \ >\ 0.0037996 H .                                               \tag{7}
$$
In detail, in the sum of the two orders, after weighting by
$\log A,\log B$, the cost of the $\Omega_i$ terms is at most
$(2L+2l)(P_1+Q+2H)$, where $P_1=\rho\log A$ is the amount
denoted by $P$ in §1. Divide by $NH$ and use (2). This costs at
most $1+f_0+4l/D+0.00005$ since $L\le(1+f_0)D/4+9$ and
$l\le0.095D$. The remaining costs besides $k/N$ are less
than $0.50001$. To obtain the last inequality in (7), sum over
the four identical triangles. In coordinates $a=4l/D,\ b=k/N$
the mesh is $4/D,1/N$. The summand is positive and decreasing
on $a+b\le\kappa$. The lower-left rectangles used in the sum
cover at least $a+b\le\kappa-1/N$. Therefore the coefficient of
$H$ is at least
$$
 \frac14\int_0^{\kappa-1/N}
       (\kappa-1/N-b)\left(0.46384-b-\frac{\kappa-1/N-b}{2}\right)db
                  >0.0037996 .
$$

## 5. Real volume

Multiply each column belonging to scalar power $z^{j-t}$
by $\sqrt{\binom nj}$. The determinant acquires the factor
$\prod_{j=0}^n\binom nj^{d/2}$. For a fixed underlying row on
(3), project the scalar row of derivative order $k$ off the
earlier scalar rows of that same list index or target derivative.
By Hadamard's inequality we can use these residual norms.

For the weighted polynomial vector
$(\sqrt{\binom nj}z^j)_{j=0}^n$, at a real point $z_0$,
the residual norm of the ordinary Taylor row of order $k$ is
$$
              \sqrt{\binom nk}\,(1+z_0^2)^{n/2-k}.               \tag{8}
$$
Indeed this is the symmetric tensor of $n$ copies of $(1,z)$
in the orthonormal basis of symmetrized elementary tensors.
Rotate $(1,z_0)$ to the first axis. The first coordinate then
has value $\sqrt{1+z_0^2}$ and the second has slope
$1/\sqrt{1+z_0^2}$. Subtracting earlier rows leaves just the
coordinate with $k$ second factors. This proves (8), also
with reversed coordinates at infinity.

Let $h(x)=-x\log x-(1-x)\log(1-x)$, with $0\log0=0$.
Use
$$
 n h(j/n)-\log(n+1)\le\log\binom nj\le n h(j/n)
$$
by bounding the modal probability in the binomial distribution
of parameter $j/n$. For the labels $0_\delta$ formula (8)
costs at most $n h(k/n)/2+n/2-k$ bits, and for $\infty_\delta$
at most $n h(k/n)/2$. At a target (8) gains the additional factor
$|z_0|^{k-t}$ by the frame and the scaled derivative. Since
$(1+z_0^2)/|z_0|=2|E|$ and the geometric mean of $|E|$ is
$\sqrt{|X+X^{-1}|}<\sqrt6$, the mean cost at a target is at most
$$
                      n h(k/n)/2+2.293(n/2-k).                   \tag{9}
$$
Here $k<n/2$. Each added coordinate row costs at most $n/2$.

Here are explicit allowances for the remaining factors.

1. The underlying row on (3), including $B_0$ when appropriate,
   has Euclidean norm below $2^{10^9(H+1)}$. For the defining
   rows each series coefficient through $J$ is below $2^{20J+20}$
   by the binomial expansion with $|X|^{\pm1}<6$ and
   $1\le|\alpha|<7$. For the target rows the absolute values of
   $U,V,s,1/s$ are below $2^{12}$. Use the four variables
   $U+V,U-V,s,1/s$ and §2. Their derivatives have degree at
   most three and coefficient sum at most $3\cdot6+37+36=91$, including
   $\Delta(1/s)=-C(U^2-V^2)/s$. Starting degree is at most
   $L+2$, increasing by at most two per step, always below
   $10^7$. Each step increases the coefficient sum by at most
   $2^{30}$. Indeed $91\cdot10^7<2^{30}$. These bounds suffice even after summing over $d$.
   Since $m/(2DN)<1.037$, the contribution after normalization
   is below $3\cdot10^{-8}H$.
2. Write $b=k/N$ in all scalar sums. Replacing $n h(k/n)$ by
   $N h(b)$ and $n$ by $N$ costs less than $2\cdot10^{-7}N$ per
   row. Indeed $n-N=4d$ and the entropy increment is at most
   $(n-N)\log(4n)$ by integration of $\log(x/(x-k))$.
   In particular the ratio to $N$ decreases beyond our lower
   bound on $N$.
3. At each label the number of constant rows using order $k<N$
   lies between $D(1-b)$ and $D(1-b)+2$. At each target
   the number lies within two of $D(\kappa-b)_+/4$. Thus fewer
   than $100N$ coordinate rows are added. Indeed summing the
   lower estimates gives at least $2DN(1+f_0)-8N$, whereas
   $d\le 2D(1+f_0)+72$.

Subtracting the column scaling and using the four label and four
target counts gives, with $\ln$ denoting a natural logarithm,
$$
\begin{aligned}
 \frac{\langle\log|\mathcal D|\rangle}{2D N^2}
 &\le \int_0^1(1-b)\big(h(b)+1/2-b\big)\,db
          -\frac{1+f_0}{4\ln 2}\\
 &\quad +\frac12\int_0^\kappa(\kappa-b)
                    \left(\frac{h(b)}2+2.293(1/2-b)\right)\,db
          +0.000015+3\cdot10^{-8}H .                                    \tag{10}
\end{aligned}
$$
In the column scaling use $\int_0^1 h(b)\,db=1/(2\ln2)$.
For detail on rounding, the upper errors of two rows per level
per label or target cost at most $16N\cdot2N/(2DN^2)$.
The coordinate rows cost at most $100N\cdot n/(4DN^2)$.
The errors in replacing sums divided by $N$ with integrals
are below $100/N$ by total variation (each integrand has
variation below ten). The lower binomial estimate for the
scaling loses below $2\log(n+1)/N$. These errors and item 2
are covered by the displayed allowance.

The first line of (10) is $1/12-f_0/(4\ln2)<0.070314$.
The target integral including its prefactor is below $0.039802$.
For example, with $y=\kappa$, $a=1-y$,
$$
 (\ln 2)\int_0^y(y-b)h(b)\,db
 =\frac{5(y^3+a^3)}{36}+\frac19-\frac a4
                   -\frac{y^3\ln y+a^3\ln a}{6}.
$$
Hence (7) implies $0.0037996H<0.110131+3\cdot10^{-8}H$,
contrary to $H\ge29$. This proves (1).
