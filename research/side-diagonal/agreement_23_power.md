# A prime diagonal gcd below the new cutoff

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the full nine-root hypotheses of the
[adjusted operator estimate](agreement_23_large.md), with
agreement of the primitive side and the diagonal.

**Theorem.** If $B<2^{39}$, then $h=1$.

## 1. Enumeration

Suppose $h\ge2$ and $B<2^{39}$. The
[diagonal lower bound](agreement-23-product.md),
the uniform height corollary of the adjusted operator estimate
and $2A^4<5B$ give
$$
        2^{33}<B=q^h<2^{39},\qquad \ln\ln x<56,\qquad A=p^g<1100 .
$$
Here $q\equiv1\bmod8$ and $p\equiv\pm1\bmod8$ are distinct.
Use the [local relation](agreement-23-product.md#1-a-local-relation-for-a-unit-supported-at-the-side-prime)
with $X=w_3/w_2$ and $S=w_1w_2$. In particular
$$
 X=(c+w\sqrt2)/B,\quad B<c<4B,\quad p^2\mid w,\qquad
                   (X^2-1)S^2\equiv1\pmod{q^{2\ell}}
$$
at the place over $q$ where $X$ has order $h$.

Write $\xi=3+2\sqrt2$. For each split prime $t$ up to
$\lfloor\sqrt{2^{39}-1}\rfloor$, the function
$\texttt{split}$ of [mixed_common.py](../mixed-lines/mixed_common.py)
uses an exact sieve and verifies a generator
$\pi_t=(u+v\sqrt2)/t$ with $u^2-2v^2=t^2$, $t\nmid u$,
$t<u<3t$ and $v>0$. Thus $1<\pi_t<\xi$ and its two finite
orders at $t$ are $\pm1$, with no other finite support.

As $X$ has norm one and support only at $q$, we can conjugate
all elements and the chosen place together to take
$X=\pi_q^h\xi^i$ for some integer $i$. For each $q$ enumerate
every $h\ge2$ in range, reducing the corresponding power of
$\pi_q$ by powers of $\xi$ to the interval $[1,\xi)$.
Multiplications by $\xi^{-2},\xi^{-1},1,\xi$ now suffice
because $1/8<X<8$ and $\xi^2>8$. Keep both signs of $w$,
discard $c\ge4B$, and try every possible $p<1100$ with
$p^2\mid w$, allowing extra primes irrespective of $g$.

## 2. A congruence with bounded coefficients

Write $S=\pi_p^j\xi^u$ with
$|j|=2k-g$ and $|u|<|j|+2$ as in
[the exponent estimate](agreement-23-product.md#2-a-bound-on-the-two-exponents).
In particular $|j|,|u|<2e^{56}/\ln7+2<10^{26}$.

Set $m$ minimal with $M=q^m\ge2^{240}$, so $m\le60$ and
$m<\ell$. Indeed [the individual exponent bound](../mixed-lines/mixed_individual.md)
gives $\ell>20h$, so $q^\ell>2^{660}$ while
$q^m<2^{240}q<2^{260}$. Lift $\sqrt2$ from $-c/w\bmod q$ to $a$ modulo
$M^2$, using Newton iteration. Evaluate
$X=B/(c-wa)$ by unit division there. On units the map
$$
        \lambda(z)=\frac{z^{(M/q)(q-1)}-1}{M}\pmod M
$$
is well defined by Euler's theorem and additive on products.
Putting $U=\lambda(\pi_p^2)$, $V=\lambda(\xi^2)$ and
$Y=\lambda(X^2-1)$ gives
$$
                  -jU-uV\equiv Y\pmod M .
$$
Use the distance test of the [diagonal lower bound](agreement-23-product.md#3-enumeration-and-precision).
If $d=\gcd(U,V,M)$ does not divide $Y$ the congruence is
impossible. Otherwise divide all four quantities by $d$,
swapping $U,V$ if needed so that $V$ is a unit. The
Euclidean algorithm produces $r\ge0,k\in\mathbf Z$ with
$rV\equiv kU\pmod M$. Consequently the least absolute
residue of $kY/V$ modulo $M$ is at most
$(r+|k|)10^{26}$. The checker verifies a strict violation
for every remaining tuple, proving the theorem.

## 3. Reproduction

Run the [checker](agreement_23_power.py) with assertions enabled
and the Python standard library.

~~~sh
PYTHONPATH=../mixed-lines python3 -B agreement_23_power.py
~~~

The output counts powers $q^h$, admissible traces after
reduction, and pairs of a trace with a possible side prime.

~~~text
powers 15140 traces 35449 pairs 2549
~~~
