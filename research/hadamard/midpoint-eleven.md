# The eleventh ratio interval for opposite endpoint signs

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of
[the preceding intervals](midpoint-nine.md), including
$A=k+\delta m$, $B=k-\delta m$, $\delta=\epsilon\zeta$.

**Theorem.** A square $L_b$ is impossible for $10A<B<11A$,
and also for $B=11A$ when $\delta=-1$.

This follows for $\sigma=1$ from the
[steep calculation](midpoint-steep.md) when $\delta=1$
and the [signed-root expansion](midpoint-far.md) when
$\delta=-1$. Together with the previous intervals the result
gives nonsquareness for $-5k/6<m\le5k/6$, $m\ne0$.

## 1. The negative local sign

Suppose $L_b$ square and $\sigma=-1$. Write
$$
     (A,B)=r(1,10)+s(1,11),\qquad r=11A-B,\qquad s=B-10A.
$$
Here $s\ge1$ and $r\ge0$ is even, since $A\equiv B\pmod2$.
Use the same Laurent basis, row encoding and tests as in
[the preceding calculation](midpoint-nine.md). Take the following
groups of three polynomials in [file order](midpoint_eleven.json).

| $\delta$ | $(x,y)$ | $g=x+10y$ | $l=x+11y$ | largest bound $W$ |
|---|---|---|---|---|
| 1 | $(36,-2)$ | 16 | 14 | 1737049259461759660437762178003659503 |
| $-1$ | $(12,0)$ | 12 | 12 | 733202554428189955582 |

For $\delta=-1$ apply all the tests verbatim with $j=11$,
including the boundary resultants at $r=0$.

For $\delta=1$ assume $r>0$. The full-place and two-ray tests
give integral $F$ of order at least $G=16r+14s$ at $p$.
The numerator gcd at $(36,-2)$ is a power of two, so some $F$
attains this order. Now $G\ge46$, with $G\ge60$ except when
$(r,s)=(2,1)$. The bounds in the first group satisfy
$$
       W<\min(13^{46},5^{60}).
$$
It remains to consider $p=5$ and $(A,B)=(3,31)$.
The restricted ratio calculation and two-list interval sieve
exclude all nonzero integers $F/5^{46}$ of absolute value at
most $\lfloor W/5^{46}\rfloor$ for every polynomial.
This proves the theorem.

## 2. Reproduction

Run the [verifier](midpoint_eleven.py) from the repository root
with standard Python 3.10 or later and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_eleven.py
~~~

Each line gives $\delta$, the polynomial count, largest bound $W$,
number of residual checks, largest $\lfloor W/p^G\rfloor$
and total number of interval trials.

~~~text
1 3 1737049259461759660437762178003659503 3 12223 395
-1 3 733202554428189955582 24 3003197662937 2173815
~~~
