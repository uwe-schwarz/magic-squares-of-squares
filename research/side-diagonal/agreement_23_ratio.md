# An alternating height estimate for agreement of lines 2 and 3

**Proposed proof, AI-generated and unrefereed.**

Use the orientations and coordinates of §1 of the
[adjusted operator proof](agreement_23_large.md), without its
lower bounds on $H$ and $\omega$. The estimate
below uses only $x,z_i,y_i$ and holds for every slope.
Take base-two logarithms, writing
$$
      H=\log B,\quad t=\frac{\log A}H,\quad
      \omega=\frac{2\ell}h,\qquad
      \eta=\frac{k\log p}{\ell\log q} .
$$
For each positive integer $n$ put $P_n=4\lfloor n^2/4\rfloor/n$.

**Theorem.** Under these hypotheses
$$
 \begin{aligned}
 \omega\eta&\ge (1-1/n)\omega+(2-1/n)t-P_n
                   -\frac{7(n-1)+\log 10}{H},\\
 \omega\eta&\le (1+1/n)\omega+(2+1/n)t+P_n
                   +\frac{7(n+1)+(1+1/n)\log 10}{H}.
 \end{aligned}
$$

## 1. A recurrence with alternating local costs

Put $u_0=b=w_1/w_2$ and $u_1=a=1/(w_2w_1)$. Two adjacent
terms $u,v$ satisfy
$$
       Q_u(v)=\big(1+(1-X^{-2})u^2\big)v^2-6uv
                          +(1-X^2+u^2)=0                        \tag{1}
$$
by the corner equation. Extend the sequence in both directions
by taking the other root, with multiplicity. We claim that
every term is finite, nonzero and of norm one, and that at
the chosen place over $q$
$$
           v_q(u_{2j})\ge2h,\qquad v_q(u_{2j+1})=0 .
$$
These assertions hold for the initial pair. Given two terms,
the leading coefficient of $Q_u$ has order zero for an even
central index and $-2h$ for an odd one. Since $\bar X=1/X$
and $\bar u=1/u$, the constant coefficient is $u^2$ times
the conjugate leading coefficient. Thus both roots are finite
and nonzero, and conjugation takes the pair to its reciprocals.
As one root already has norm one, so does the other. The
sum of the two roots has order at least $2h$ in either case,
so the local assertions propagate. Symmetry of (1) completes
the induction.

For absolute logarithmic heights $H_j=\mathsf h(u_j)$ we get
$$
        H_{j-1}+H_{j+1}-2H_j\le 7+2H\,\mathbf1_{\{j\text{ odd}\}} .
                                                                    \tag{2}
$$
Indeed in passing from $(u^2,u,1)$ to the coefficients of
$Q_u$ there is no nonarchimedean loss off $q$. At either
place over $q$ the loss is at most $2h$ orders. For even
indices it is zero at the chosen place since $v_q(u)\ge2h$.
At its conjugate, divide both vectors by $u^2$ and apply
the same argument to the reciprocal element and $1/X$,
interchanging first and last coefficients. At real embeddings
the maximum row sum of the coefficient transformation is
at most 64 by $|X|^{\pm1}<8$. Factoring the binary quadratic
costs at most one more bit, proving (2).

## 2. Summation

We have
$$
   2H_0=(\omega+t)H+e_0,\qquad
   2H_1=(\omega\eta-t)H+e_1,\qquad 0\le e_i<\log10
$$
by the orders of $a,b$ and the bounds
$|w_i|^{\pm1}<\sqrt2+\sqrt3$ for $i=1,2$,
since $(\sqrt2+\sqrt3)^2=5+2\sqrt6<10$.
Writing $\Delta_j$ for the left
side of (2) gives
$$
 \begin{aligned}
 0\le H_n&=H_0+n(H_1-H_0)+\sum_{j=1}^{n-1}(n-j)\Delta_j,\\
 0\le H_{-n}&=H_0-n(H_1-H_0)+\sum_{j=0}^{n-1}(n-j)\Delta_{-j}.
 \end{aligned}
$$
The sum of $n-j$ over positive odd $j<n$ is $\lfloor n^2/4\rfloor$.
Substitution of (2) proves both inequalities.

## 3. A numerical consequence for nine roots

Under the full grid hypotheses with nine distinct roots,
$$
                     \boxed{0.8<\eta<1.21,\qquad k>175g.}
$$
Indeed the [simultaneous residue test](agreement_23_range.md)
gives $H>39$ and the
[diagonal exponent bound](../mixed-lines/mixed_diagonal_56.md)
gives $\omega>112$. Also $t<0.2583$ by
$A^4<(100/41)B$ and $\log(100/41)<1.294$.

We refine the seven-bit real allowance in (2). For real $z$
put $m(z)=\max(1,|z|)$. If $u=u_j$ at this embedding and
$v,w$ are the two roots of $Q_u$, the actual real factor
accounting for the second difference is
$$
      D_j=|1+(1-X^{-2})u^2|\frac{m(v)m(w)}{m(u)^2}.
$$
Indeed the product of the leading coefficients cancels
by the product formula. At finite places the maximum
coefficient norm equals the corresponding product with the
two root factors by the Gauss norm property. At the conjugate
real embedding the factor $D_j$ is unchanged, since
$u,v,w,X$ become their reciprocals and the leading coefficient
becomes the old constant coefficient divided by $u^2$.
Thus take $X\ge1$ and put $R=X^2-1<63$.

If both roots are at most one in absolute value the numerator
is at most $1+u^2$. If both are at least one it equals
$|u^2-R|$. In the mixed case the sum of the roots bounds
the numerator by $6|u|+1+u^2$. Hence
$$
     D_j\le\max(2+6/m(u),R/m(u)^2)<64,\qquad D_jD_{j+1}<256 .
$$
For the second bound take $v=u_{j+1}$ and $M=m(u)m(v)$.
Equation (1) gives $R\le 2M^2+6M+1$ since $u^2+v^2\le M^2+1$.
Thus $R/M<16$, by this inequality for $M\le4$ and $R<63$
for $M\ge4$. The product is at most
$\max(64,2R+6R/M,R^2/M^2)<256$.

We also have $H_j\ge H$ at every odd index. Indeed
$u_1^2\equiv -1\bmod q^{2h}$ at the chosen place by the
corner equation and the orders of $a,b,D,X$. Neighbouring
odd-index terms have sum of order at least $2h$ by §1,
so the congruence holds at all odd indices. Consequently
$(u_j+1/u_j)/2$ is rational of order at least $2h$ there.
Write $u_j=(c+d\sqrt2)/M_0$ with integral numerators and
least positive denominator $M_0$. Thus $B^2\mid c$ and
$c\ne0$. Since a norm-one element has opposite orders at
split places and zero orders elsewhere,
$$
  2H_j=\log M_0+\log\max(|u_j|,1/|u_j|)\ge\log|c|\ge 2H .
$$

Take $n=9$ in §2. For the forward weighted sum of real logs,
pair adjacent indices starting with index one. Assign at most
six bits to the first of each pair and at most eight to the
pair together. Thus the sum is at most
$6(8+6+4+2)+2(7+5+3+1)=152$ bits. For the backward sum
start at index zero and keep one last unpaired index, giving
$6(9+7+5+3+1)+2(8+6+4+2)=190$. Using $H_9,H_{-9}\ge H$
we obtain
$$
 \begin{aligned}
 \omega\eta&\ge\frac{8\omega+17t-78}{9}
                         -\frac{304/9+3.33}{39},\\
 \omega\eta&\le\frac{10\omega+19t+78}{9}
                         +\frac{380/9+(10/9)3.33}{39}.
 \end{aligned}
$$
Dividing by $\omega>112$ gives the bounds on $\eta$.
Dividing the lower estimate by $2t$ instead gives
$k/g>175.03$, proving the corollary.
