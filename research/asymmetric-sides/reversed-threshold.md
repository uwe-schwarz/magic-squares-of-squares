# Four target points from minimum slope 32768

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Under the two-change hypotheses of the
[four-target argument](reversed-jets.md), we prove
$$
          \boxed{\min(\rho,\sigma)\ge32768
                    \quad\Longrightarrow\quad AB<2^{30}.}
$$
This uses only the seven roots. We keep the geometry, matching,
independence and scalar norm formulas of that argument. The new
estimates account for the individual list indices and the full
gain from scaling the columns. The
[arithmetic check](reversed_threshold.py) uses only rational
arithmetic in Python 3.

## 1. Amounts at the two primes

Keep the notation of [§1](reversed-jets.md#1-amounts-at-the-two-primes).
All logarithms are base two except $\ln$. Suppose $H\ge30$ and put
$a=\log A$, $b=\log B$, so $H=a+b$, $P=\rho a$ and $Q=\sigma b$.
We may arrange $\rho\le\sigma$. If necessary replace
$(w_1,w_2,w_3)$ by $(1/w_2,1/w_1,w_3)$ and exchange the sides,
primes and gcds. This fixes $X$ and interchanges $u,v$, preserving
the two-change orders after relabeling.

We first show $a/H<0.8062$. This is automatic for $A<B$. For
$A\ge B$ use the [discriminant triple](unbounded.md#2-a-discriminant-with-a-second-order-error)
in its two-change orientation, with the positive $w_i$ before any
sign adjustments to their residues. Put $D_0=\lfloor\rho/3\rfloor$.
The bound $C_1=2^{25/2}$ at degrees $D_0,D_0+1$ from
[§3 of the weighted estimate](weighted-height.md#3-application-to-the-height)
applies here. To check its range, the triple has real bound
$$
             416\cdot240(j+1)5632^j<2^{25j/2}
                  \qquad(j\ge10^4).
$$
Indeed in the [numerical estimate](numerical.md#1-the-discriminant-triple)
the variable $T=X$ has $T+T^{-1}<6$, removing the factor
$(81/36)^j$. The inequality follows at $10^4$ and by comparison
of consecutive ratios. Both degrees exceed $10^4$ here. This local
use of the triple requires neither a lower bound on $a$ nor the
larger slope cutoff used for the height conclusion in that section.
Since
$\min(\rho-3-2D_0,4D_0-1-\rho)\ge\rho/3-5$,
the triple's norm bound gives
$$
 (\rho/3-5)a\le(2\rho/3+3)b+(25/2)(\rho/3+1).
$$
Solving with $H\ge30$ gives the decreasing bound
$$
 \frac aH\le\frac{2\rho/3+3+(25/2)(\rho/3+1)/30}{\rho-2}
              <0.8062 .
$$

Since $S(P+Q)-2H=(Q-P)(1/\rho-1/\sigma)$, only $Q>P$
needs consideration for an upper bound. Use the
[height recurrence](numerical.md#2-a-one-sided-height-recurrence)
with 146 steps in the form
$Q\le(1+1/146)(P+3)+147(H+7)$. It gives
$$
 \frac{Q-P}{\rho H}
 \le\frac{0.8062}{146}+\frac{3(1+1/146)/30+147(1+7/30)}{32768}
 <0.011058 .
$$
Thus $\rho/\sigma=b/(Q/\rho)>0.1938/(0.8062+0.011058)$ and
$$
                         S(P+Q)<2.00844H.                       \tag{A}
$$

## 2. Finite lower bound

Use the construction in [§§2–4](reversed-jets.md#2-a-curve-its-eight-lists-and-the-reversal),
including the signs making the unit residues of $u,v$ equal to one.
The parameters remain
$$
 \begin{gathered}
  J=10^7,\quad N=2\lfloor J/(2S)\rfloor,\quad D=NS,\quad
  \kappa=19/50,\quad f_0=\kappa^2/4=0.0361,\\
  L=\lceil(1+f_0)D/4\rceil+8,\quad
  d=8L,\quad n=N+4d,\quad t=n/2,\quad m=d(n+1).
 \end{gathered}
$$
Now $9999999<D\le10^7$, $N>1.638\cdot10^{11}$,
$d\le20722072$ and $m/(2DN)<1.037$. These bounds suffice for
the same packing and independence proof.

At a label replace the common factor in §4 by
$$
 B_j=2^{2j+6}(AB\alpha)^2(AB)^j
  \begin{cases}
     X^{-j}&\text{at }0_\delta,\\
     X^{j}&\text{at }\infty_\delta .
  \end{cases}
$$
After removing the initial factors, all powers of $X$ in the
root coefficients through order $j$ are in $[0,2j]$ at zero and
$[-2j,0]$ at infinity. This also holds for products at total
order at most $j$. The shift therefore leaves powers in $[-j,j]$,
cleared by $(AB)^j$. The initial factors use at most two copies of
$1/\alpha$ or $X/\alpha$. Multiplying them by $(AB\alpha)^2$
gives algebraic integers since $AB\alpha,ABX,AB$ are integral.
The dyadic denominators divide $2^{2j+6}$ as before. Let
$\mathcal D$ denote the resulting nonzero determinant.

The local row operations can use the unscaled lists, as the
scalings are nonzero. At a matched place for the first line of (4)
in that argument, the series use $X$ at a zero of $X$ and $1/X$
at a pole of $X$. Hence all list coefficients are integral there.
For the second line the list coefficient of index $j$ costs at
most $2j$ and $\Omega_i=\omega_i+2$. In either case the product
of that coefficient with $r^j$ has normalized order at least
$j\omega_i$. Since $j\omega_i+\max(0,a_{ij})\ge N$, we can omit
the $-2J$ in (6). The derivative and frame costs are unchanged.

In the sum over the two places, weighted by $\log A,\log B$
and divided by $NH$ as in (7), the $\Omega_i$ terms cost at most
$$
 \frac{(2L+2l)(P+Q+2H)}{NH}
 <\left(\frac{1+f_0}2+\frac{18}D+\frac{2l}D\right)
                 \left(2.00844+\frac{2D}N\right)
$$
by (A). The remaining cost is $1/2+k/N+(4l+2d)/N$.
Write $x=4l/D$ and keep its coefficient in the error estimate.
The excess over $1+f_0+x+1/2+k/N$ is below
$$
 \begin{aligned}
 &\left(0.51805+\frac{18}D\right)
                 \left(2.00844+\frac{2D}N\right)-1.0361
      +\frac{2d}N+x\left(0.00422+\frac{2D}N\right)\\
 &\hspace{35mm}<0.0049+0.0044x .
 \end{aligned}
$$
Thus the summand in (7) is bounded below using
$0.4590-1.0044x-k/N$. This is decreasing and positive throughout
the triangle $x+k/N\le\kappa$. Put $y=\kappa-1/N$. On the smaller
triangle of side $y$ the mean of each coordinate is $y/3$.
The same lower-left rectangle argument therefore gives
$$
 \frac{\langle\log|\mathcal D|\rangle}{2DN^2}
 \ \ge\ H\frac{y^2}{8}\left(0.4590-\frac{2.0044y}{3}\right)
 > 0.003701 H .                                                  \tag{B}
$$

## 3. Real costs on the fixed curve

At a label the mean log of the Euclidean norm of the underlying
row on the curve, including $B_j$, is at most
$$
                         (H+11)j+2H+45 .
$$
Indeed the nonconstant part inside either root has absolute
coefficient sum below $2^8$ since $|X|^{\pm1}<6$. The binomial
coefficients of the square root have absolute value at most one.
The coefficient of index $i$ is therefore bounded by $2^{8i+1}$
before the initial factors, whose absolute values are at most one.
Products of two series at index $i$ have coefficients bounded by
$(i+1)2^{8i+2}\le2^{9i+2}$. These bounds up to $j$ suffice for
every entry. Passing to the row norm adds less than 13 bits.
In $B_j$ the mean log of $|X|$ is zero and $|\alpha|<7$.

Put $w_i'=N/\omega_i$ for $i=p,q$, so $\sum_i w_i'=D$.
For $1\le j<w_i'$ the integrand
$(x+1)(N(1-x/w_i')+1)$ on $[j-1,j]$ is at least $j a_{ij}$.
Integration gives
$$
 \sum_{0\le j<w_i'} j a_{ij}
 \le \frac{N(w_i')^2}6+\frac{Nw_i'}2+\frac{(w_i')^2}2+w_i'.
$$
Since $\sum_i(w_i')^2\le DN/32768$, the four labels give
$$
 \frac{4\sum_i\sum_{0\le j<w_i'}j a_{ij}}{2DN^2}
 \le \frac1{3\cdot32768}+\frac2N .
$$
The normalized total for these underlying rows is therefore below
$$
 (H+11)\left(\frac1{3\cdot32768}+\frac2N\right)
       +\frac{1.037(2H+45)}N < 0.000010174 (H+11).
$$

At a target use variables $U+V,U-V,s,1/s$, each of absolute
value at most $2^{13}$. The degree through the last derivative
is at most $L+2+2l<4.5\cdot10^6$. The initial coefficient sum
is at most one. By [§5](reversed-jets.md#5-real-volume), each
differentiation increases this sum by a factor at most
$91\cdot4.5\cdot10^6<2^{30}$. Thus the row norm costs at most
$13\cdot4.5\cdot10^6+30\cdot950000+13<9\cdot10^7$ bits.
At scalar level $k$ the four targets use at most
$D(\kappa-k/N)_++8$ rows. Summing this decreasing function gives
at most $DN\kappa^2/2+D\kappa+8N<0.037\cdot2DN$ such rows.
Their normalized cost is below $0.037\cdot9\cdot10^7/N<0.000021$.

## 4. Scalar entropy and conclusion

Use the weighted residual norms (8)–(9) of the four-target argument.
In this section write $b=k/N$ and use the binary entropy $h$.
The leading counts at level $k<N$ are $4D(1-b)$ label rows and
$D(\kappa-b)_+$ target rows. The errors of at most two rows per
level per point are charged at the original $n$ below.

Keep the gain from $n^2/N^2\ge1+2(n-N)/N$ in the column scaling.
As $d\ge2(1+f_0)D$, the gain beyond the term in (10) is at least
$$
                    \frac{1+f_0}{2\ln2}\frac{n-N}N
$$
before rounding. On the other hand
$$
 n h(k/n)-N h(k/N)
   =\int_N^n \log\frac{x}{x-k}\,dx
   \le(n-N)\log\frac{1}{1-b}.
$$
With the factor $1/2$ on the entropy, the normalized increment
for the leading counts costs at most
$$
     \frac{n-N}N\left(\frac{1}{4\ln2}+\frac{\kappa^2}8\right)
$$
before rounding, since
$\int_0^1(1-b)\log(1/(1-b))\,db=1/(4\ln2)$ and
$\log(1/(1-b))<1$ on $[0,\kappa]$.
For the linear increments only the two labels with $M=0$ and the
four targets contribute. Their corresponding bound is
$$
             \frac{n-N}N\left(\frac14+
                               \frac{2.293\kappa^2}8\right).
$$
The two costs together have coefficient less than $0.671$,
whereas the column gain has coefficient greater than $0.747$.
Thus one may replace $n$ by $N$ in the main terms at no net cost.

The lower row counts of §5 give at least $2DN(1+f_0)-8N$
prescribed rows. Since $d\le 2D(1+f_0)+72$ and $n=N+4d$,
the number of coordinate rows needed to complete the matrix is
at most
$$
       d(n+1)-2DN(1+f_0)+8N\le80N+4d^2+d<10600N.
$$
Each costs at most $n/2$ bits. The total rounding allowance is
$$
 \frac{16}D+\frac{2650n}{DN}+\frac{100}N+
                   \frac{2\log(n+1)}N<0.000270 .
$$
The terms cover the level counts at a cost of at most $2N$ per
row, the added coordinate rows, the errors from replacing sums
by integrals and the column binomial lower bound. The extra
integrands above also have variation below ten each, with
$(1-b)\log(1/(1-b))$ extended by zero at one, so the total
variation allowance $100/N$ still suffices.

The two main terms of (10) remain below $0.070314$ and $0.039802$.
Consequently (B) gives
$$
           0.003701H < 0.110407 + 0.000010174(H+11),
$$
which is impossible for $H\ge30$. This proves the claimed bound.
