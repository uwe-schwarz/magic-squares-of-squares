# Further ratio intervals for opposite endpoint signs

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of
[the seventh ratio interval](midpoint-seven.md). In particular
$A=k+\delta m$, $B=k-\delta m$ and $\delta=\epsilon\zeta$.
The two nonmatching blocks are unrestricted.

**Theorem.** A square $L_b$ is impossible when $7A<B\le10A$.

For $\sigma=1$, this follows from
[the steep calculation](midpoint-steep.md) for $\delta=1$
and [the signed-root expansion](midpoint-far.md) for $\delta=-1$.
Together with the previous intervals and $A>6B$ in the steep
calculation, this gives nonsquareness for $0<|m|\le9k/11$.

## 1. Laurent certificates for $\sigma=-1$

Suppose $L_b$ is square and $\sigma=-1$. Write
$j=\lceil B/A\rceil$. For the interval $(j-1)A<B\le jA$ use
$$
          (A,B)=r(1,j-1)+s(1,j),
          \qquad r=jA-B\ge0,\qquad s=B-(j-1)A\ge1.
$$
Since $A\equiv B\pmod2$, $s$ is even when $j=8,10$ and $r$
is even when $j=9$. Use the following leading pairs for the
[coefficient groups](midpoint_nine.json) in file order.
Each group uses the same row encoding and seven basis entries
as in the [original calculation](midpoint-opposite.md#3-leading-coefficients).

| $j$ | $\delta$ | $(x,y)$ | $g=x+(j-1)y$ | $l=x+jy$ | largest bound $W$ |
|---|---|---|---|---|---|
| 8 | 1 | $(-48,8)$ | 8 | 16 | 1198847904258601696081011073 |
| 9 | 1 | $(-63,9)$ | 9 | 18 | 315183788657130811189472 |
| 10 | 1 | $(-60,8)$ | 12 | 20 | 153812132046262399840161719927430778754 |
| 8 | -1 | $(-20,4)$ | 8 | 12 | 67021020220244026 |
| 9 | -1 | $(12,0)$ | 12 | 12 | 240621784979257592 |
| 10 | -1 | $(12,0)$ | 12 | 12 | 50031862739294098317 |

Apply the [seventh-interval tests](midpoint-seven.md) verbatim
with the two rays above. The full-place calculation and both
exceptional-place inequalities give integral $F$ of order at
least $G=rg+sl$ at $p$. At $r>0$ the leading numerator gcd
is a power of two. At $r=0$ the pairwise resultant gcd of the
boundary polynomials in $\alpha^j/\beta$ is supported on two
and three. Therefore some polynomial attains order $G$.
For each polynomial, enumerate the finitely many $p,r,s$
with $p^G\le W$ and the specified parity. The restricted ratio
calculation and two-list interval sieve exclude every nonzero
integer $F/p^G$ of absolute value at most $\lfloor W/p^G\rfloor$.
This proves the claim.

## 2. Weighted truncation

For efficiency the exceptional-place calculation assigns weight
one to $\alpha^2$ and weight $j-1$ to $\beta^2$. If an initial
monomial has exponents $(i,h)$ after the basis shifts, a further
term of weighted degree $d$ increases **both** ray orders by at
least $2d$. It therefore suffices to retain weighted degrees through
$$
      \left\lfloor\tfrac12\max\{g-i-(j-1)h,\ l-i-jh,\ 0\}\right\rfloor
$$
maximized over all initial monomials. Equivalently, insert
$\beta^2$ with exponent $j-1$ in the second series variable,
truncate by total degree as before and divide every resulting
second exponent by $j-1$. The code checks this division is exact.

## 3. Reproduction

Run from the repository root with standard Python 3.10 or later
and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_nine.py
~~~

Each line gives $j$, $\delta$, the polynomial count, largest bound
$W$, number of residual checks, largest $\lfloor W/p^G\rfloor$
and total number of interval trials.

~~~text
8 1 3 1198847904258601696081011073 3 51490 507
9 1 3 315183788657130811189472 9 82623539093 786976
10 1 3 153812132046262399840161719927430778754 6 16911822767 930458
8 -1 3 67021020220244026 3 1 1
9 -1 3 240621784979257592 12 985586831 103235
10 -1 3 50031862739294098317 3 839 51
~~~
