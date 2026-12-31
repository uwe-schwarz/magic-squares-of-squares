# The remaining boundary at the eleventh ratio

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of
[the eleventh interval](midpoint-eleven.md). The following
calculation treats $B=11A$, $\delta=1$, $\sigma=-1$.

**Theorem.** A square $L_b$ is impossible in this case.
Consequently $L_b$ is nonsquare throughout $0<|m|\le5k/6$.

Suppose $L_b$ square. Write $P=p^A$ and $U=\lambda^A$.
Use the seven Laurent basis entries of
[the original calculation](midpoint-opposite.md#3-leading-coefficients).
For each polynomial, the full-place test and the single ray
$(1,11)$ give an integer $F$ divisible by $P^h$ and satisfying
$|F|\le W$. Here $h$ is the target order per unit of $A$.
The [weighted truncation](midpoint-nine.md#2-weighted-truncation)
now assigns weight eleven to $\beta^2$.

## 1. Large prime powers

For $P\ge61$ take the three polynomials in the first group of
[the eleventh interval](midpoint_eleven.json) and $h=14$.
The pairwise resultant gcd of the three polynomials on the
boundary line, in the unit $\alpha^{11}/\beta$, is $2^{34}$.
Thus at least one $F$ has order precisely $14A$ at $p$.
For each polynomial enumerate all prime powers $P\ge61$
with $p\equiv1\pmod4$ and $P^{14}\le W$.
The [inert-prime test and two-list sieve](midpoint-seven.md#2-restricting-the-ratio-at-inert-primes)
exclude every nonzero integer $F/P^{14}$ in the required
interval, using the same inert primes below 252.

## 2. Small prime powers

Use one [further polynomial](midpoint_endpoint.json) for each
of $P=5,13,17,25,29,37,41,53$ in this order, now with $h=10$.
Each record consists of a list of inert primes, a separate
witness prime and the polynomial in the same row encoding.
Compute the allowed residues $R_q$ of $F$ by the same
restricted ratio test at every prime $q\equiv3\pmod4$ below 368.
For every prime on the list the verifier checks $R_q=\{0\}$.
At the witness prime it checks $0\notin R_q$.
Thus with $M$ the product of the listed primes we obtain
$$
          0\ne F=D J,\qquad D=P^{10}M,\qquad
          J\in\mathbf Z,\qquad |J|\le\lfloor W/D\rfloor.
$$
Indeed $P$ and $M$ are coprime. At each unlisted prime we
retain the restriction $J\bmod q\in D^{-1} R_q$.
The two-list sieve leaves no nonzero integer in the interval.
This proves the claim.

## 3. Reproduction

Run the [verifier](midpoint_endpoint.py) from the repository root
with standard Python 3.10 or later and assertions enabled.

~~~sh
python3 -B research/hadamard/midpoint_endpoint.py
~~~

The first line gives the polynomial count, largest bound $W$,
number of residual checks, largest $\lfloor W/P^{14}\rfloor$
and total number of interval trials. Each subsequent line gives
$P$, the number of listed primes, the witness prime,
$\lfloor W/D\rfloor$ and the number of interval trials.

~~~text
3 1737049259461759660437762178003659503 93 175871085552 536236
5 24 79 48036864 18189
13 19 127 3321132 2586
17 19 103 1335717 3361
25 15 7 298539 1402
29 15 47 1590254 3127
37 15 19 1350 76
41 15 19 1 1
53 15 7 0 1
~~~
