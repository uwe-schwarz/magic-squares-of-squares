# Opposite endpoint signs at a deficient midpoint

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [signed offsets and phases](common-parts.md#1-statement) of a
primitive grid of nine distinct positive squares with center $e^2$.
Suppose one prime power $p^k\parallel e$ has signed index $m$ at
$a$, with $|m|<k$, and full indices at $b,c,d$. The two endpoint
signs at $c,d$ are opposite. All other center primes are full with a
common parity $\epsilon$. Of the matching directions
$(1,-\epsilon,\pm1,\mp1)$, one is absent and the other has a
prime-power block $N$. The two nonmatching directions are unrestricted.

**Theorem.** If $0<|m|\le k/3$, the product $L_b$ of the two outer
root gcds at $1\pm a$ is nonsquare.

The [next four intervals](midpoint-sectors.md) extend the range through
$5k/7$. The [steep interval](midpoint-steep.md) also covers
all $5k/7<\delta m<k$ in the orientation of §1.
The [seventh interval](midpoint-seven.md) and
[signed-root bounds](midpoint-far.md) together extend the
two-sided range to $0<|m|\le3k/4$.
The [next three intervals](midpoint-nine.md) extend the two-sided
range further to $0<|m|\le9k/11$ for both signs of $\delta$.
The [eleventh interval](midpoint-eleven.md) and its
[remaining boundary](midpoint-endpoint.md) reach $5k/6$.
The [twelfth interval](midpoint-twelve.md) gives
$0<|m|\le11k/13$, including both endpoints.
For $m=0$ see the earlier proofs for
[one orientation](split-y-13.md) and [the other](split-y-31.md).
For equal endpoint signs see [the companion calculation](midpoint-equal.md).
Here an explicit set of Laurent polynomials detects the first
nonvanishing term at the exceptional prime. A separate resultant
test includes the two boundary slopes.

## 1. Orientation

Suppose $L_b$ square. If needed, interchange $c,d$ and negate $b$
so that $N$ has row $(1,-\epsilon,-1,1)$. Orient the exceptional row
positively at $c$. Write it as $(m,\zeta k,k,-k)$ with $\zeta=\pm1$,
and put
$$
       \delta=\epsilon\zeta,\qquad A=k+\delta m,\qquad B=k-\delta m.
$$
Write $\lambda=\pi/\bar\pi$ for the phase of $p$ and
$\rho=\gamma/\bar\gamma$ for that of $N$, with odd real parts
for both Gaussian parameters, of norms $p$ and $N$.
Let $\beta_1,\beta_2$ be the phases of the two nonmatching blocks,
using $1$ for an absent block. Thus
$$
\begin{aligned}
 Z_a&=\beta_1\beta_2\rho\lambda^m,&
 Z_b&=(\beta_1\beta_2/\rho)^\epsilon\lambda^{\zeta k},\\
 Z_c&=(\beta_1/\beta_2)\lambda^k/\rho,&
 Z_d&=(\beta_1/\beta_2)\rho/\lambda^k .
\end{aligned}
$$
In the [axial identities](axial-bound.md#1-a-quartic-equation)
take
$$
\begin{aligned}
 U&=Z_a Z_b^{-\epsilon}Z_c/Z_d=\lambda^{m+(2-\delta)k},\\
 X&=Z_a Z_b^{-\epsilon}Z_d/Z_c=\lambda^{m-(2+\delta)k}\rho^4,\\
 v&=\beta_1^4\lambda^{m+\delta k},\qquad
 w=\beta_2^4\lambda^{m+\delta k},\qquad
 t=\pm\lambda^{2k}/\rho^2,\qquad h=t^2=U/X .
\end{aligned}
$$
The support of $N$ gives $U\ne\pm X$ and $UX^3\ne-1$.
Use $T=h_0/Z_a$ where $h_0^2=R_a-(R_c-R_d)/2$ is the nonzero
rational square from the
[product identity](../free-support/full-labels.md#2-a-product-identity).
Choose $T\equiv1$ at the unique pole of $\rho$, as $U,v,w$ are
units there. With $F_0=(\beta_1\beta_2)^2$,
$$
       (1+h)T^2=1+\frac1{vwX^2}
               =1+\frac{\lambda^{4(k-m)}}{\rho^8 F_0^2}.            \tag{1}
$$

## 2. Two local parameters

Use $Y,S,V$ and the seven entries $\mathcal B$ of the
[intermediate edge proof](intermediate-edge.md#1-two-local-parameters),
with $U,X$ as above. At the zero of $\lambda$ put
$$
    \alpha=\begin{cases}U&\delta=1,\\1/X&\delta=-1,\end{cases}
    \qquad \beta=t/\alpha .
$$
Their orders are $A,B$ respectively. In either case
$t=\alpha\beta$, $X=1/(\alpha\beta^{1+\delta})$. Put
$$
  K=1+6h^2+h^4,\qquad
  L=-1+5h-h^2+h^3+(1-h)Y,\qquad C=Y-(1-h)^2.
$$
The [quartic identity](axial-bound.md#1-a-quartic-equation) gives
$$
 Y^2=K+4\alpha^4(1+\beta^8),\qquad
 T^2=\frac{2U^2X^2(1+h)+L}{2U^2X^2(1+h)^2-2(1-h)^2}=\frac{P}{D}.
$$
With $I=1/T$, $J=(\alpha/\beta)^\delta/\bar T$,
the following expressions have only unit denominators.

For $\delta=1$ use
$$
\begin{aligned}
 P&=1+h+\beta^4L/2,&D&=(1+h)^2-\beta^4(1-h)^2,\\
 J^2&=\frac{K+(1-h^2)Y}{2P},& R&=1+\alpha^2\beta^6 .
\end{aligned}
$$
For $\delta=-1$ use
$$
\begin{aligned}
 P&=-\beta^4(1+h)-L/2,& D&=(1-h)^2-\beta^4(1+h)^2,\\
 J^2&=\frac{(1+h)^2-\beta^4(1-h)^2}
 {\alpha^4(1+h)+(1-h+5h^2-h^3+(h-1)Y)/2},& R&=\alpha^2+\beta^2.
\end{aligned}
$$
Indeed conjugating (1) gives $h/\bar T^2=1+h-1/T^2$.
Substitute $P/D$ and clear denominators using the square of $Y$.

We have $T^2\equiv1$ by (1). For $\delta=-1$ the formula for $P/D$
therefore forces $Y\equiv-1$. For $\delta=1$, let
$E=(\beta_1/\beta_2)^2$. Compare the leading terms of $c+d=2a$,
$c-d=2b$ after multiplication by $2\mathrm i\lambda^{2k}/\rho^2$.
As $a$ has order at least $-2|m|>-2k$, this gives
$E-E^{-1}\equiv0$ and $E+E^{-1}\equiv2\epsilon/F_0$. Hence
$F_0^2\equiv1$. The last term in (1) is $\beta^4/F_0^2$, so
$$
       \frac1{F_0^2}=\frac{(1+h)P-D}{\beta^4 D}
                    =\frac{K+(1-h^2)Y}{2D}.
$$
This forces $Y\equiv1$.

Thus $Y\equiv\delta$, and the displayed formulas give
$I\equiv\sigma$ for some $\sigma=\pm1$ and $J^2\equiv1$.
Choose the sign of $t$ so $J\equiv1$. This changes only the
sign of $\beta$ among the two parameters. We now have series
in $\alpha^2,\beta^2$ for $Y,I,J$ by square roots and inversion
with the indicated constant terms. Their coefficients are in
$\mathbf Z[1/2]$. They converge to the required values at the
chosen place over the odd prime $p$.


## 3. Leading coefficients

For a row $[i,j,l,[c_0,\ldots,c_d]]$ in
[the coefficient file](midpoint_opposite.json) include
$X^i\sum_{n=0}^d c_n t^{j+n}\mathcal B_l$ in $H$. Take
$F=(H+\bar H)/2\in\mathbf Q$. Recall
$$
 \mathcal B=(1,Y,S,V,S\bar S,V\bar S/(X^2t^3),V\bar V),
 \qquad S=(1+1/(UX^3))I,\qquad V=CI .
$$
Multiply each basis entry or its conjugate by
$\alpha^i\beta^j$ using the exponent pair in the following table.
The last three entries are real.

| $\delta$ | Entries | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| $+1$ | Original | 0,0 | 0,0 | 0,0 | 0,0 | 3,5 | 4,4 | 5,3 |
| $+1$ | Conjugate | 0,0 | 4,4 | 3,5 | 5,3 | 3,5 | 4,4 | 5,3 |
| $-1$ | Original | 0,0 | 0,0 | 0,2 | 0,0 | 1,3 | 2,4 | 3,5 |
| $-1$ | Conjugate | 0,0 | 4,4 | 1,1 | 3,5 | 1,3 | 2,4 | 3,5 |

The resulting series are
$$
 (1,Y,R I,C I,R^2 I J,CR I J,C^2 I J)
$$
in the original row, with the two single factors $I$ in entries
2 and 3 replaced by $J$ for the conjugate. For example
$\bar V=C(\beta/\alpha)^\delta J/h^2$ since $\bar Y=Y/h^2$.

Let $(u,v)=(1,2)$ for $A<B$ and $(2,1)$ for $A>B$.
The hypotheses give the unique decomposition
$$
         (A,B)=r(1,1)+s(u,v),\qquad r\ge0,\quad s=|A-B|\ge2
$$
with $r,s$ integers and $s$ even. The [verifier](midpoint_opposite.py)
uses the following groups in order. The pair $(x,y)$ specifies a
possible leading monomial. Put $g=x+y$, $l=ux+vy$.

| Group | $\delta$ | $\sigma$ | $(u,v)$ | $(x,y)$ | $(g,l)$ | Polynomials |
|---|---|---|---|---|---|---|
| 1 | $+$ | $+$ | 1,2 | $-2,4$ | 2,6 | 3 |
| 2 | $+$ | $+$ | 2,1 | $2,2$ | 4,6 | 3 |
| 3 | $+$ | $-$ | 1,2 | $-2,4$ | 2,6 | 3 |
| 4 | $+$ | $-$ | 2,1 | $6,-4$ | 2,8 | 3 |
| 5 | $-$ | $+$ | 1,2 | $0,4$ | 4,8 | 4 |
| 6 | $-$ | $+$ | 2,1 | $4,-2$ | 2,6 | 4 |
| 7 | $-$ | $-$ | 1,2 | $-2,4$ | 2,6 | 3 |
| 8 | $-$ | $-$ | 2,1 | $4,0$ | 4,8 | 3 |

For every polynomial the code verifies that every nonzero
$\alpha^a\beta^b$ term of $2F$ satisfies
$$
                     a+b\ge g,\qquad ua+vb\ge l.
$$
This takes a finite expansion. For each initial exponent pair
$(a_0,b_0)$ after removing the table multipliers, a term of total
degree $n$ in the squared variables increases both weights by at
least $2n$. Thus it suffices to include
$2n\le\max(g-a_0-b_0,l-ua_0-vb_0)$, including equality.

It follows that each $F$ has order at least $G=rg+sl$ at the
zero of $\lambda$. At least one achieves this order.

* If $r>0$, equality of both weights forces $(a,b)=(x,y)$.
  The numerators of its coefficients in the group have gcd a
  power of two, so at least one is a unit.
* If $r=0$, retain all terms on $ua+vb=l$. Their exponent
  pairs differ from $(x,y)$ by multiples of $(v,-u)$. The ratio
  $\alpha^v/\beta^u$ is a unit. After removing a monomial of order
  $G$ and clearing powers of two, each nonempty sum becomes an
  integer polynomial in $(\alpha^v/\beta^u)^4$. The code verifies
  the step of four for each sum. If they all vanished in the
  residue field, $p$ would divide every pairwise resultant,
  computed by Sylvester determinants. For two constants use
  their gcd instead. The gcd of all these integers has no prime
  factors except possibly two and three. Since $p\equiv1\bmod4$,
  simultaneous vanishing is impossible.

## 4. Integrality and the small cases

At the unique pole of $\rho$ the
[edge check](intermediate-edge.md#3-the-certificate-checks)
applies verbatim with local parameter $t$, unit $U$ and $T\equiv1$.
It verifies integrality for every $F$, and rationality covers
both conjugate places over $p$ and over the prime of $N$. The
basis is integral at the remaining odd places. At two all phases
are one modulo four and $T$ is a unit. Thus $H$ is integral there
by the same formulas, and so is its real part. We now have a
nonzero integer $F$ in each applicable group with
$$
           p^G\le |F|\le |H|\le W,
$$
where $W$ is the absolute coefficient sum with basis weights
$1,4,4,7,16,28,49$.

For every polynomial the code checks $W<\min(13^{2l},5^{4l})$.
This leaves only $p=5$ and $s=2$. For each $r\ge0$ with
$5^{2l+rg}\le W$ it excludes all nonzero integers
$F/5^{2l+rg}$ up to the resulting absolute bound. Indeed,
$\lambda=(-3+4\mathrm i)/5$ up to conjugation, and
$U=\lambda^A$ or $\lambda^{A+2B}$ for $\delta=1$ or $-1$.
Conjugating all entries preserves $F$. For each inert prime in
the check, $t$ is a square in the norm-one group, since $-1$ is
a square there. The function **possible** from
[the edge verifier](edge_intermediate.py) enumerates these
values of $t$, puts $X=U/t^2$ and takes all possible roots
$Y,S,V$ of their square equations subject to conjugation and
$V(1+1/(UX^3))=SC$. It retains all possible real parts, even
when this last relation has zero multiplier. No candidate survives
all reductions. This proves the theorem.

## 5. Reproduction

Run from the repository root with standard Python 3.10 or later
and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_opposite.py
~~~

Each output line gives the group, polynomial count, $g,l$,
largest $W$, interior numerator gcd, boundary gcd after removing
powers of three, and pairs of the absolute quotient bound and
last inert prime used in each residual check.

~~~text
1 3 2 6 4387 1 2 []
2 3 4 6 22715 32 1 []
3 3 2 6 6355652053 1 32 [(23, 31), (24, 43), (26, 59), (1, 7)]
4 3 2 8 371098922 2 256 []
5 4 4 8 283517286899 16 64 [(1, 23)]
6 4 2 6 110173 1 1 []
7 3 2 6 633116499628 1 1048576 [(2182, 83), (87, 83), (3, 67), (2554, 127), (102, 83), (4, 47), (2593, 79), (103, 103), (4, 83)]
8 3 4 8 255087491197 1 2048 [(1, 59), (1, 31), (1, 11)]
~~~
