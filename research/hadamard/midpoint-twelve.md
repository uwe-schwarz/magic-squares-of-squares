# The twelfth ratio interval for opposite endpoint signs

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of
[the preceding intervals](midpoint-eleven.md). In particular
$A=k+\delta m$, $B=k-\delta m$ and $\delta=\epsilon\zeta$.

**Theorem.** A square $L_b$ is impossible for $11A<B\le12A$.

For $\sigma=1$ the result follows from
[the steep calculation](midpoint-steep.md) for $\delta=1$
and [the signed-root expansion](midpoint-far.md) for $\delta=-1$.
Together with the [preceding boundary](midpoint-endpoint.md)
and earlier intervals, this gives nonsquareness for
$0<|m|\le11k/13$.

## 1. Two rays

Suppose $L_b$ square and $\sigma=-1$. Write
$$
      (A,B)=r(1,11)+s(1,12),\qquad r=12A-B,\qquad s=B-11A.
$$
Here $r\ge0$ and $s$ is positive and even because
$A\equiv B\pmod2$. Use the [Laurent basis and row encoding](midpoint-opposite.md#3-leading-coefficients)
with the following first two groups of three polynomials in
[file order](midpoint_twelve.json).

| $\delta$ | $(x,y)$ | $g=x+11y$ | $l=x+12y$ | largest bound $W$ |
|---|---|---|---|---|
| 1 | $(36,-2)$ | 14 | 12 | 36803896876933089457164146213891377260762210458658 |
| $-1$ | $(12,0)$ | 12 | 12 | 114608833818013021203696 |

Apply the [seventh-interval tests](midpoint-seven.md)
with these two rays and [weight eleven](midpoint-nine.md#2-weighted-truncation).
Each polynomial gives an integer $F$ divisible by $p^G$ with
$G=rg+sl$. At $r>0$ the numerator gcd at $(x,y)$ is a power
of two. At $r=0$ the pairwise resultant gcd of the boundary
polynomials in $\alpha^{12}/\beta$ is supported on two and
three. Thus at least one $F$ has order precisely $G$ at $p$.
Enumerate $p,r,s$ with $p^G\le W$ for each polynomial.
The two-list sieve excludes every nonzero $F/p^G$ in the
required interval, except that we defer nine cases for
$\delta=1$ to the next calculation.

## 2. Fixing the exceptional phase

For these nine triples $(p,A,B)$ use one polynomial each,
in the third group of the file. The last nine output lines
below specify the triples and target orders $E$ in file order.
Use the same full-place test. At the exceptional prime
we can now use the numerical value of $\alpha=\lambda^A$.

Choose $a,b>0$ with $p=a^2+b^2$ and $a$ odd. By conjugating
if needed take $\lambda=(a+b\mathrm i)/(a-b\mathrm i)$.
Use the embedding in $\mathbf Q_p$ with $a+b\mathrm i\equiv0\pmod p$.
Lift $\mathrm i$ modulo $M=p^E$ by Newton iteration, checking
the root and its residue. Then
$$
        \alpha=p^A u,\qquad u=(a-b\mathrm i)^{-2A},
        \qquad \beta=p^B v
$$
for units $u,v$. Collect the coefficients $c_{xy}$ of
$\alpha^x\beta^y$ in $2F$ with $d=Ax+By<E$.
For each shifted monomial $\alpha^i\beta^j$ we need only
weighted degrees through
$\lfloor(E-1-Ai-Bj)/(2A)\rfloor$ in the squared variables
with weights one and eleven, since $B\ge11A$.

The [verifier](midpoint_twelve.py) checks $d\ge0$ at every
nonzero collected term. It then verifies separately for every
second exponent $y$ that
$$
             \sum_{x\,:\,Ax+By<E} c_{xy}\,p^{Ax+By}u^x
                    \equiv 0\pmod M .
$$
Multiplying each congruence by $v^y$ gives $M\mid F$,
since $p$ is odd. Grouping by $y$ allows cancellation among
different first exponents.

Finally put $L=\lfloor W/M\rfloor$. Start with every integer
in $[-L,L]$, including zero. For successive inert primes
$q\equiv3\pmod4$, retain $n$ only when $Mn$ is an admissible
residue of $F$ in the [restricted ratio test](midpoint-seven.md#2-restricting-the-ratio-at-inert-primes).
No integer survives in any case. This proves the theorem.

## 3. Reproduction

Run from the repository root with standard Python 3.10 or later
and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_twelve.py
~~~

The first two lines give $\delta$, the polynomial count, largest
bound $W$, number of residual checks, largest $\lfloor W/p^G\rfloor$
and total number of interval trials. The other lines give
$p,A,B,E,L$ and the final inert prime.

~~~text
1 3 36803896876933089457164146213891377260762210458658 36 152501085 385134
-1 3 114608833818013021203696 3 1922817 1780
5 2 24 48 175 67
13 2 24 36 0 23
17 2 24 34 0 19
29 2 24 28 0 19
37 2 24 26 0 7
41 2 24 26 0 71
5 3 35 60 0 19
5 4 48 60 0 19
5 4 46 60 0 19
~~~
