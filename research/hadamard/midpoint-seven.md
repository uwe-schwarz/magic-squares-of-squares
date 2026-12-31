# The seventh ratio interval for opposite endpoint signs

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [opposite endpoint hypotheses and orientation](midpoint-opposite.md).
Thus the exceptional prime power $p^k$ has row $(m,\zeta k,k,-k)$
on $a,b,c,d$, with $|m|<k$. The full rows have common parity
$\epsilon$, with $(1,-\epsilon,1,-1)$ absent and the block
of $(1,-\epsilon,-1,1)$ a prime power. Both nonmatching blocks
are unrestricted.

**Theorem.** A square $L_b$ is impossible when $6A<B\le7A$
and $\sigma=-1$. Here $\delta=\epsilon\zeta$, $A=k+\delta m$,
$B=k-\delta m$ and $\sigma$ is the
[local sign at the exceptional prime](midpoint-opposite.md#2-two-local-parameters).

The other local sign in this interval is covered for $\delta=1$
by [the steep calculation](midpoint-steep.md) and for $\delta=-1$
by [the signed-root expansion](midpoint-far.md).
Together with the entire range $A>6B$ in the steep calculation
and the [four earlier intervals](midpoint-sectors.md), this gives
nonsquareness for $0<|m|\le3k/4$ under these hypotheses.

## 1. Two groups of Laurent polynomials

Suppose $L_b$ is square and $\sigma=-1$. Use $U,X,t,h,Y,S,V$
and the seven basis entries of the
[opposite-sign computation](midpoint-opposite.md#3-leading-coefficients).
Write
$$
      (A,B)=r(1,6)+s(1,7),\qquad r=7A-B\ge0,\qquad s=B-6A\ge1.
$$
Since $A\equiv B\pmod2$, $r$ must be even. In the
[coefficient file](midpoint_seven.json) each group has three
polynomials using the same row encoding as in that proof. Use these
leading exponents and weights in file order.

| $\delta$ | $(x,y)$ | $g=x+6y$ | $l=x+7y$ | largest bound $W$ |
|---|---|---|---|---|
| $+1$ | $(-42,8)$ | 6 | 14 | 482613790294507450178 |
| $-1$ | $(-16,4)$ | 8 | 12 | 35689422679565792 |

Apply the [same two-ray test](midpoint-sectors.md#2-local-tests-and-integer-bounds)
with rays $(1,6)$ and $(1,7)$. The [verifier](midpoint_seven.py)
checks integrality at the full pole, both lower bounds on the
order of each term and the absolute bounds $W$. The numerator
gcd at $(x,y)$ is a power of two, so when $r>0$ at least one
polynomial attains order $G=rg+sl$. At $r=0$ the polynomials
on the boundary line use $\alpha^7/\beta$ as the unit variable.
The gcd of their pairwise resultants is supported on two and
three. Again at least one polynomial attains order $G$, since
$p\equiv1\pmod4$. Consequently some nonzero integer $J$ satisfies
$$
             F=p^G J,\qquad |J|\le L=\lfloor W/p^G\rfloor.
$$
The positive weights in the table make the list of
$(p,r,s)$ with $p^G\le W$ finite for each polynomial.

In the series arithmetic the variables are the squares of the
two local parameters. We store a term of indices $(i,j)$ at
$(i,6j)$ while multiplying series, then undo this change before
testing the rays. The truncation is valid because the contribution
to either ray weight is at least $2(i+6j)$. In particular no
coefficient on a tested boundary can be discarded this way.

## 2. Restricting the ratio at inert primes

For each remaining case use every prime $q\equiv3\pmod4$ below 252.
Reduce in $\mathbf F_{q^2}=\mathbf F_q[\mathrm i]$ and take $U$
from the [orientation formulas](midpoint-opposite.md#1-orientation).
Thus $U=\lambda^A$ if $\delta=1$, and $U=\lambda^{A+2B}$ otherwise.
As before, one choice of $\lambda$ suffices by conjugation.

We first restrict $h=t^2$ using the four phases. Put
$W_j=Z_j^2=R_j+\mathrm i j$ for $j=a,b,c,d$. The identities
$$
       h=W_c/W_d,\qquad U^2=W_a W_b^{-\epsilon} h
$$
follow directly from the orientation formulas. Enumerate
$W_j$ among the squares of norm-one elements. Enforce
$c=a+b$, $d=a-b$, and require both
$R_a\pm(R_c-R_d)/2$ to be squares in $\mathbf F_q$, including
zero, as follows from the
[product identity](../free-support/full-labels.md#2-a-product-identity).

Also require $W_j^{(q+1)/4}$ to agree for $j=b,c,d$. Indeed,
the Gaussian parameter $\gamma_j$ of each full phase has
norm $e$ and $Z_j=\gamma_j^2/e$. Since $\gamma_j^{q+1}=e$,
the bit $Z_j^{(q+1)/2}$ equals the quadratic character of $e$
at $q$. All denominators here are units because $e$ has only
split prime factors.

For each choice of $\epsilon$ record $W_c/W_d$ against the
corresponding $U^2$. Apply the
[previous inert-prime calculation](midpoint-opposite.md#4-integrality-and-the-small-cases)
with $X=U/t^2$, keeping only squares $t$ of norm-one elements
whose square occurs in this list. Thus both signs of $t$ remain
available, as $-1$ is a square in the norm-one group. The resulting
set contains every possible residue of $F$. Divide it by $p^G$
modulo $q$ to obtain the allowed set for $J$.

## 3. Sieve in the finite interval

If an allowed set is empty the corresponding case is already excluded.
Otherwise select some of the coprime moduli with product $M>2L$
and divide the selected moduli into two lists. For each list compute
all sums of
$$
          u_q (M/q) ((M/q)^{-1}\bmod q)
$$
over its moduli, with $u_q$ ranging over the allowed set at $q$,
reducing the sums to $[0,M)$. For sums $x$ and $y$ in the respective
lists, the admissible integers congruent to $x+y$ modulo $M$
and lying in $[-L,L]$ must be among
$$
          x+y,\qquad x+y-M,\qquad x+y-2M.
$$
For each $x$ and each shift, binary search in the sorted second
list gives precisely the $y$ producing integers in the interval.
Check each nonzero integer obtained against the remaining moduli.
The choice of the lists affects only the time required. No nonzero
integer survives. This proves the theorem.

## 4. Reproduction

Run from the repository root with standard Python 3.10 or later
and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_seven.py
~~~

Each line gives $\delta$, the polynomial count, largest bound $W$,
number of residual checks, largest $L$ and total number of interval trials.

~~~text
1 3 482613790294507450178 18 79071443401 606385
-1 3 35689422679565792 9 146183875 50092
~~~
