# Alternation of Taylor pairs for two partial sides

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Under the seven-root hypotheses with two changes, each row of
the following table gives
$$
          \min(\rho,\sigma)\ge R\quad\Longrightarrow\quad AB<2^{H_0}.
$$
The last two columns give parameters of the proof. The
[checker](alternating_steps.py) uses rational arithmetic only.

| $R$ | $H_0$ | $1000\kappa$ | $m_0$ |
|---:|---:|---:|---:|
| 68 | 435 | 370 | 7 |
| 70 | 360 | 370 | 7 |
| 80 | 200 | 375 | 8 |
| 90 | 150 | 380 | 8 |
| 95 | 120 | 380 | 8 |
| 105 | 100 | 385 | 9 |
| 112 | 90 | 385 | 9 |
| 125 | 78 | 385 | 9 |
| 140 | 70 | 390 | 10 |
| 150 | 65 | 390 | 10 |
| 165 | 60 | 395 | 11 |
| 180 | 55 | 395 | 11 |
| 210 | 50 | 400 | 12 |
| 225 | 48 | 400 | 12 |
| 250 | 45 | 400 | 13 |
| 290 | 42 | 405 | 14 |
| 325 | 40 | 405 | 15 |
| 345 | 39 | 405 | 15 |
| 370 | 38 | 405 | 16 |
| 400 | 37 | 410 | 16 |
| 435 | 36 | 410 | 17 |
| 480 | 35 | 410 | 18 |
| 535 | 34 | 410 | 19 |
| 605 | 33 | 415 | 20 |
| 700 | 32 | 415 | 22 |
| 825 | 31 | 415 | 23 |
| 975 | 30 | 420 | 25 |
| 1250 | 29 | 420 | 29 |
| 1700 | 28 | 425 | 33 |
| 2600 | 27 | 425 | 41 |
| 4700 | 26 | 430 | 55 |
| 14000 | 25 | 435 | 95 |

This is a refinement of the [four-target argument](reversed-jets.md).
We retain its notation and use its §§1–5. We give all changes below,
including a reduction of the auxiliary degree in the Wronskian,
a separate finite gain from the labels and a further gain from
alternation of the determinant. The last observation arose in a
parallel examination of the mixed case.

## 1. Two height estimates

Write $a=\log A$, $b=\log B$, $H=a+b$, $P=\rho a$,
$Q=\sigma b$ with base-two logarithms throughout, except for $\ln$.
Fix a row of the table and suppose that $H\ge H_0$. Arrange
$R\le\rho\le\sigma$. If necessary replace
$(w_1,w_2,w_3)$ by $(1/w_2,1/w_1,w_3)$ and exchange the sides,
primes and gcds. This fixes $X$, interchanges $u,v$ and preserves
the two-change orders after relabeling.

Before making residue sign choices we have
$$
 \frac aH\le c=
 \frac{2R/3+3+C_0(R/3+1)/H_0}{R-2},\qquad
 C_0=\begin{cases}
  12.5 & R\ge3000,\\
  12.6 & 900\le R<3000,\\
  13.5 & R<900.
 \end{cases}
$$
This is automatic for $A<B$. For $A\ge B$ use the
[discriminant triple](unbounded.md#2-a-discriminant-with-a-second-order-error)
with $d_0=\lfloor\rho/3\rfloor$. The
[real bound](numerical.md#1-the-discriminant-triple) at
degrees $j=d_0,d_0+1$ improves to
$$
             416\cdot240(j+1)5632^j<2^{C_0 j}
$$
since $X+1/X<6$ removes the factor $(81/36)^j$ as in
[the weighted estimate](weighted-height.md#3-application-to-the-height).
Check at $j=1000,300,22$, respectively, then compare consecutive ratios.
These are the only degree restrictions needed for the real bound.
The triple's norm estimate is
$$
 (\rho/3-5)a\le(2\rho/3+3)b+C_0(\rho/3+1),
$$
which gives the stated decreasing bound after solving for $a/H$.

Let $T=1/\rho$, $r=\rho/\sigma$, $S=T(1+r)$, and put
$$
 \epsilon=\frac c{m_0}
     +\frac{3(1+1/m_0)/H_0+(m_0+1)(1+7/H_0)}{R},
 \qquad r_0=\frac{1-c}{c+\epsilon}.
$$
Use the [height recurrence](numerical.md#2-a-one-sided-height-recurrence)
in the form $Q\le(1+1/m_0)(P+3)+(m_0+1)(H+7)$.
It gives $(Q-P)/(\rho H)\le\epsilon$. Thus
$$
 0<T\le1/R,\qquad 0<r_0\le r\le1,\qquad
 K=S(P+Q)/H\le2+\delta,\qquad \delta=(1-r)\epsilon.
$$
Indeed $r=b/(Q/\rho)$, and $S(P+Q)-2H=(Q-P)T(1-r)$.

## 2. A smaller scalar degree

Keep §§2–3 of the four-target argument with the indicated $\kappa$,
$f_0=\kappa^2/4$ and the new degree $n$ below. In particular
$$
 \begin{gathered}
 J=10^7,\qquad N=2\lfloor J/(2S)\rfloor,\quad D=NS,
 \quad L=\lceil(1+f_0)D/4\rceil+8,\\
 d=8L,\quad n=N+2\lceil0.81D\rceil,\quad t=n/2,\quad m=d(n+1).
 \end{gathered}
$$
Put $D_*=9999999$, $\eta=1/(34D_*)$. Then
$$
 D_*<D\le J,\qquad 1/N<\eta,\qquad
 d<2.097D,\qquad n+1\le (1+1.621S)N<1.048N.
$$

The coupling in §3 there works for every $0<\kappa\le0.44$ by
the same two disjoint intervals of length $\kappa$, and
$12+4S<64$, so (5) holds. To reduce $n$, at each scalar point $x$
put $u_x=\dim(W\cap A_{x,1})$ in that proof. In an adapted
basis in the local dual frame, $w-u_x$ coordinates of the
differential are regular.
Their derivatives remain regular. Only the $u_x$ polar
coordinates can cost derivative orders, together at most
$$
                 w u_x-u_x(u_x+1)/2.
$$
Indeed the derivative orders in a determinant term are distinct
members of $0,\ldots,w-1$. A common scalar factor in a Wronskian
can be removed exactly to the power $w$ by triangularity.

Divide the resulting degree inequality by $w$. For each of the
four targets use $u_x\le D\kappa/4+1$, and for each label use
$u_x\le\min(w,D+2)$. When $w\le D+2$, the label derivative cost
is at most $2w$ after division. When $w>D+2$, it is at most
$4(D+2)-2(D+2)^2/w$. In either case after subtracting the
Wronskian term $w+1$, it is at most
$(4-2\sqrt2)(D+2)$. Therefore a dependence would imply
$$
      n-N\le(4-2\sqrt2)(D+2)+D\kappa+4<1.62D.
$$
This is impossible. Complete the independent rows with standard
coordinate rows, exactly as there.

## 3. Finite gains from the labels

In §4 there replace the common label multiplier by
$$
 B_j=2^{2j+6}(AB\alpha)^2(AB)^j
  \begin{cases}
     X^{-j}&\text{at }0_\delta,\\
     X^{j}&\text{at }\infty_\delta .
  \end{cases}
$$
The sign subscript here is as in the list table. After removing
initial factors, powers of $X$ in the root coefficients through
index $j$ lie in $[0,2j]$ at zero and $[-2j,0]$ at infinity.
This holds for products at total order at most $j$ as well.
After shifting, the powers in $[-j,j]$ are cleared by $(AB)^j$.
The initial factors involve at most two copies of $1/\alpha$
or $X/\alpha$. Multiplying them by $(AB\alpha)^2$ gives integers
of the number field since $AB\alpha,ABX,AB$ are integral.
The dyadic denominators divide $2^{2j+6}$ as before.

Write $s^e f$ for the curve part of a column. At a zero of
$X$, each infinity-label row has normalized order at least
$2h$ in this column, where $h=L-e-b(f)$. Indeed the first $h$
powers of the local parameter come from the frame, the monomial
and the indicated poles of $f$. Thus the remaining series uses
index $j-h$, which costs at most $2(j-h)$ when $j\ge h$,
against the gain $2j$ from $(AB)^j X^j$. The entry vanishes
if $j<h$. At a pole of $X$ use instead the zero-label rows
with $h=L+e$ and the factor $(AB)^j X^{-j}$.

At each of the two relevant labels, the number of constant rows
at scalar level $k<N$ is at least $D(1-k/N)$, so there are
$M\ge DN$ such rows in total. At most $4(n+1)$ columns have
any given $h$. Distinct columns in every determinant term thus
give a total gain at least
$$
    2\sum_{j=0}^{M-1}\left\lfloor\frac j{4(n+1)}\right\rfloor
    \ge \frac{M^2}{4(n+1)}-M
    \ge \frac{(DN)^2}{4(n+1)}-DN.
$$
The first inequality follows by filling consecutive complete
blocks and the last partial block. Both places above each
prime give this gain. Dividing by $2DN^2$, the extra lower bound
for the mean log determinant is at least
$$
               H\left(\frac{S}{8(1+1.621S)}-\frac{S}{2D_*}\right).
                                                                  \tag{A}
$$
We use this after the local target row subtractions, which leave
each label row unchanged.

## 4. Finite gains from the targets

Keep the target rows and subtractions in §4 of the four-target
argument. Local linear combinations can use the unscaled lists
since the multipliers are nonzero. For the first line of (4)
there the matched list has integral series coefficients because
it uses $X$ at a zero of $X$ and $1/X$ at a pole. For the second
line the coefficient of index $j$ costs at most $2j$ and
$\Omega_i=\omega_i+2$. In either case, after multiplication by
the local parameter to power $j$, the coefficient has order
at least $j\omega_i$. Hence $j\omega_i+\max(0,a_{ij})\ge N$
allows omission of $-2J$ in (6).

In addition the derivative multiplier $C(U^2-V^2)$ and all its
logarithmic derivatives in the local parameter have order at
least zero at a zero of $M(P)$ and at least $-2(\omega_i+1)$ at
a pole of $M(P)$. For the first line this follows directly from
the integral series, allowing the two powers from undoing the
frame at infinity and the order $-2$ of $C$ at a pole of $X$.
In the second line the matched initial factors $1/\alpha$
at a pole of $X$ and $X/\alpha$ at a zero of $X$ have order one.
All subsequent terms retain this gain since $\Omega_i>2$.
Thus at the former place they compensate the order $-2$ of $C$,
and at the latter they give $2-2\Omega_i=-2(\omega_i+1)$.
Logarithmic differentiation multiplies the terms by integers.

For fixed target indices $(l,k)$, average the lower bounds from
the two lines of (4), which have identical triangles. The average
of $\Omega_i$ is $\omega_i+1$. In the order sum of (7) there,
the combined frame and derivative cost divided by $NH$ is at most
$$
     (2L+2l)\frac{P+Q+H}{NH}
       \le\left(\frac{1+f_0}2+\frac{18}{D_*}+\frac{2l}D\right)
                (K+S).
$$
The remaining cost is $(t+k)/N\le1/2+0.811S+k/N$. Put
$$
 \begin{aligned}
 A_*&=\tfrac32-\left(\tfrac{1+f_0}2+18/D_*\right)(K+S)
                   -0.811S,\\
 B_*&=(K+S)/2,\qquad y=\kappa-\eta .
 \end{aligned}
$$
The normalized summand in (7) is thus bounded below by
$A_*-B_*(4l/D)-k/N$ after averaging. That function is decreasing
in both arguments $4l/D,k/N$. Its lower-left rectangles cover
the triangle of side $y$ and lie inside the triangle of side
$\kappa+4/D+1/N$. On the larger triangle the same affine function
is at least $-1$, as follows by checking
$A_*-\max(1,B_*)(\kappa+4/D_*+\eta)>-1$ with $K=2+\delta$
below. The excess area, including the factor $1/4$ in (7), is
less than $10^{-7}$. This yields a lower bound
$$
      H\left(\frac{A_*y^2}{8}-\frac{(1+B_*)y^3}{24}-10^{-7}\right).
                                                                  \tag{B}
$$

## 5. Alternation in the local series

At a fixed place above $i=p,q$ and for a fixed target pair in
(4), all its rows use the same local tensors
$$
                  J_{x_0 i j}\otimes Z_h\qquad (j,h\ge0).
$$
Here $Z_h$ is the scalar Taylor row of index $h$ in the regular
frame at the matched label $x_0$. It is zero for $h>n$.
Indeed logarithmic derivatives of the curve series only
multiply its list coefficient of index $j$ by powers of $j$.
The scalar evaluation in the basis $Z_h$ uses powers of the
matched local parameter at $P$, including the change of frame.
At a zero of $M(P)$ the coefficient of order $k$ at
$z=z(P)(1+y')$ in the $h$-th power has order at least $h-k$
since $z(P)-z(x_0)$ has order one. At a pole the $h$-th power
of $z$ or $1/z$ retains order $h$, losing $t$ to the frame.

Terms with $h+j\omega_i<N$ already occur as defining rows,
because this is exactly $h<a_{ij}$ for $h\ge0$. After removing
them, each term of index $(j,h)$ therefore gives the order used
in §4 plus at least
$$
                         h+j\omega_i-N.
$$
This includes any losses in the unscaled $J_{x_0 i j}$ as in
§4. Expand the determinant multilinearly in these series at this
place. Repeating a pair $(j,h)$ within the same target gives
proportional rows and a zero determinant. Thus in each surviving
term all pairs for that target must be distinct. The argument
applies first to finite truncations, then to the limit by
convergence. The label rows are unchanged, so (A) still applies
term by term.

Write $\beta_i=N/(D\omega_i)$, so
$\beta_p=1/(1+r)$ and $\beta_q=r/(1+r)$. Each target uses
$T_0=\sum_l r_l\ge DN f_0/2-D$ rows, by integrating the
decreasing triangle and allowing one lost unit per level.
For $0\le v\le1$ the number of distinct pairs with
$N\le h+j\omega_i<N(1+v)$ is at most
$$
         DN\beta_i(v+v^2/2)+Nv+D\beta_i(1+v)+1.
$$
In fact the available intervals in $h$ for real $j\ge0$ have
nonincreasing lengths $Nv$ up to $j=N/\omega_i$ and then
$(N(1+v)-j\omega_i)_+$. Their sum over integer $j$ is at
most their integral plus $Nv$, and each nonempty interval
contributes at most one more integer.

Set $c_*=f_0/2-5\cdot10^{-7}$. The excess over this count
of the required $T_0$ pairs, divided by $DN$, is at least
$c_*-\beta_i(v+v^2/2)$, since $1/D+3/N+1/(DN)<5\cdot10^{-7}$.
Integrating this last lower bound for $0\le v\le c_*/\beta_i<1$
bounds the sum of $(h+j\omega_i-N)/N$ divided by $DN$ from
below. The integral is
$$
                 \frac{c_*^2}{2\beta_i}
                     \left(1-\frac{c_*}{3\beta_i}\right).
$$
There are four target pairs and the same gain holds at both
places over each prime. Since
$a/\beta_p+b/\beta_q=S(P+Q)=KH$ and
$1/\beta_i\le1+1/r_0$, the extra normalized lower bound is
$$
           H K c_*^2\left(1-\frac{c_*}3(1+1/r_0)\right).
                                                                  \tag{E}
$$
In (B) + (E) the total coefficient of $K$ is negative. Indeed
$( (1+f_0)/2+18/D_*)y^2/8+y^3/48>c_*^2$ for the rows used.
Thus replace $K$ by $2+\delta$ in this combined lower bound.

## 6. Real costs and rounding

We include the estimates to make the treatment of the enlarged
matrix explicit. The mean log norm on the curve of a label row,
including $B_j$, is at most $(H+9)j+2H+45$. For either root in
§2 there, the sum of the absolute nonconstant coefficients inside
the root weighted by $(1/128)^i$ in degree $i$ is at most
$110/128+36/128^2<7/8$. The square-root series itself has
weighted sum at most eight, by the binomial series and the
bound one for its individual binomial coefficients. The initial
factors have absolute value at most one. A product at index $i$
is therefore bounded by $2^{7i+6}$. Passing to the row norm adds
less than 13 bits, $|\alpha|<7$, and the mean log of $|X|$ is zero.

Write $w_i'=N/\omega_i$, so $\sum_i w_i'=D$. Integrating
$(x+1)(N(1-x/w_i')+1)$ on $[0,w_i']$ gives
$$
 \sum_{0\le j<w_i'}j a_{ij}
      \le N(w_i')^2/6+Nw_i'/2+(w_i')^2/2+w_i'.
$$
Indeed the integrand on $[j-1,j]$ majorizes $j a_{ij}$ for
each $j\ge1$ in the sum. Since $\sum_i(w_i')^2=N^2T^2(1+r^2)$
and $m/(2DN)<1.3$, the four labels cost at most
$$
     (H+9)\left(\frac{T(1+r^2)}{3(1+r)}+2\eta\right)
                              +1.3(2H+45)\eta.                 \tag{C}
$$

At the targets $|U|^{\pm1},|V|^{\pm1}<8$ since in the second
line of (4) they come from $w_2 w_3,w_3/w_1$ up to signs.
Thus the variables $U+V,U-V,s,1/s$ have absolute values at most
$2^6$. The degree is bounded by $L+2+2l<4.9\cdot10^6$.
The initial coefficient sum is at most one and each differentiation
multiplies it by at most $91\cdot4.9\cdot10^6<2^{29}$ by §5
there. Thus the log norm costs at most
$6\cdot4.9\cdot10^6+29\cdot1100000+13<62\cdot10^6$.
Summing the upper level counts of the four targets gives at most
$DN\kappa^2/2+D\kappa+8N<0.049\cdot2DN$ such rows.
Their normalized cost is below $0.31 S$.

Use the weighted residual norms (8)–(9) of that argument. With
$z=k/N$, the leading counts at level $k<N$ are $4D(1-z)$ label
rows and $D(\kappa-z)_+$ target rows. The errors of at most two
per point and level are charged at degree $n$ below.
The column scaling gains at least
$$
                    \frac{1+f_0}{2\ln2}\frac{n-N}N
$$
beyond its main term by $n^2/N^2\ge1+2(n-N)/N$. For the binary
entropy $h$,
$$
 n h(k/n)-N h(z)
    =\int_N^n \log\frac{x}{x-k}\,dx
    \le(n-N)\log\frac1{1-z}.
$$
Including the linear terms, the increase in scalar costs for
the leading counts before rounding is at most
$$
    \frac{n-N}N
       \left(\frac1{4\ln2}+\frac{\kappa^2}8+
                   \frac14+\frac{2.293\kappa^2}8\right).
$$
Here $\int_0^1(1-z)\log(1/(1-z))\,dz=1/(4\ln2)$ and
$\log(1/(1-z))<1$ on $[0,\kappa]$. The coefficient above is
less than $0.691$ against a gain above $0.72$. Hence we may
use $N$ for $n$ in the main terms.

The lower counts give at least $2DN(1+f_0)-8N$ conditions.
As $d\le2(1+f_0)D+72$ the number of added coordinate rows is
at most $80N+d+2d\lceil0.81D\rceil<100N+2d\lceil0.81D\rceil$.
The second term costs at most
$$
           \frac{d\lceil0.81D\rceil n}{2DN^2}<0.90 S
$$
after normalization. The rounding allowance, including the
first $100N$ coordinate rows, is
$$
   \frac{16}{D}+\frac{25n}{DN}+\frac{100}N+
                     \frac{2\log(n+1)}N<0.000008.
$$
These terms cover the level errors at a cost of at most $2N$
per row, the first coordinate rows, the integral replacements
and the column binomial bound as in §5 there. The additional
integrands have variation less than ten each, so $100/N$
still suffices. For the last term use $n+1<1.048N$ and the
decrease of $\log(1.048N)/N$ for $N\ge1/\eta$.

In total, apart from (C), the upper bound is
$$
  1.21 S + 0.000008 + \frac1{12}-\frac{f_0}{4\ln2}
    +\frac12\int_0^\kappa(\kappa-z)
                   \left(\frac{h(z)}2+2.293(1/2-z)\right)dz.    \tag{D}
$$

## 7. Four corners per row

After substituting $K=2+\delta$, the lower bound on
$A_*-B_*(\kappa+4/D_*+\eta)$ is affine separately in $T,r$,
and $B_*\ge1$. The difference (A) + (B) + (E) $-$ (C) $-$ (D)
is concave separately
in those variables. Indeed $S/(1+1.621S)$ is concave and
$(1+r^2)/(1+r)=r-1+2/(1+r)$ is convex. Thus it suffices to
check both inequalities at
$$
             T\in\{0,1/R\},\qquad r\in\{r_0,1\}.
$$
The difference is affine in $H$ with negative constant term,
so strict positivity at $H_0$ suffices for $H\ge H_0$. The
[exact check](alternating_steps.py) uses the integral formula at
the end of §5 of the four-target argument, bounding natural
logarithms by the series for twice the inverse hyperbolic
tangent with a geometric tail. At all four corners of each
row the difference exceeds $10^{-5}$, a contradiction.
