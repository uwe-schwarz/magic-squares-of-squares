# A lower bound on the diagonal gcd when lines 2 and 3 agree

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [partial side and diagonal hypotheses](README.md#1-the-three-patterns)
at $x=p^kq^\ell$, one of the two largest coefficient corners.
The roots $z_1,z_2,z_3$ on the two sides and diagonal have gcds
$A=p^g,1,B=q^h$ with $x$, respectively. Both powers are strictly
partial. We use only the seven roots $x,z_i,y_i$.

**Theorem.** If the primitive side and the diagonal agree, then
$$
                         B>2^{33}.
$$

## 1. A local relation for a unit supported at the side prime

Suppose $B<2^{33}$. Equality is impossible by oddness. The
[sign calculation](README.md#3-agreement-of-2-and-3) gives
$$
       2A^4<5B,\quad p\equiv\pm1\bmod8,\quad q\equiv1\bmod8 .
$$
Thus $A<384$ and $B>960$. Use natural logarithms. Orient the
elements of norm $-1$ as in the [bounded case](agreement-23.md#1-two-valuations),
with orders
$$
    (-k+g,-k,-k)\quad\text{above }p,\qquad
    (\ell,-\ell,-\ell+h)\quad\text{above }q .
$$
Put
$$
 X=w_3/w_2,\qquad W=w_1/w_3,\qquad V=XW,\qquad S=w_1w_2 .
$$
They are positive of norm one. The corner relation gives
$$
 J S^2-6VS+K_0=0,\qquad J=1-X^2+V^2,\quad K_0=1-W^2+V^2 .
$$
At the chosen place over $q$ we have respective orders
$h,2\ell-h,2\ell,0$ for $X,W,V,S$. Hence
$$
              \operatorname{ord}_q((X^2-1)S^2-1)=2\ell ,        \tag{1}
$$
since $4\ell-2h>2\ell$ and $q\nmid6$. At the chosen place over
$p$ the orders of $X,W,V,S$ are $0,g,g,-2k+g$.
Thus $J$ has order $2k$ and $1-X^2$ has order $2g$ there.

The real bounds $|X|^{\pm1}<8$ and $|V|^{\pm1}<10$ follow
from the individual bounds on $w_i$ and their inverses,
$\sqrt2+\sqrt3$ on the two sides and $1+\sqrt2$ on the
diagonal. In particular $|J|<128$ at both embeddings.
Taking the norm of $J$, whose conjugate orders are $-2g,-4\ell$,
gives
$$
        2k\log p<4\ell\log q+2\log A+2\log128.                 \tag{2}
$$
With $T=\log x$ and $t_0=\ell\log q$, this implies $T<5t_0$,
since $\log A<\tfrac14\log(5B/2)$ and $t_0>\log B>\log960$.

## 2. A bound on the two exponents

Write $\eta=3+2\sqrt2$. Take a positive generator $\pi$ of
norm one with orders $\pm1$ above $p$, no other finite support
and $1<\pi<\eta$. The [checker](agreement_23_product.cpp)
finds and verifies such a generator for each $p$ used, as in
[the two-side enumeration](../asymmetric-sides/two-change-product.md#2-four-possible-ratios-per-pair).
The unit group gives
$$
      S=\pi^j\eta^u,\qquad |j|=2k-g,\qquad |u|<|j|+2 .
$$
Here $|S|^{\pm1}<10$. Since the denominator of $X$ is $B$ and
its finite support is at $q$, the absolute logarithmic heights satisfy
$$
 \begin{aligned}
 \mathsf h(X^2-1)&\le2\mathsf h(X)+\log2<\log B+\log16<26,\\
 \mathsf h(\pi)&<(\log384+\log\eta)/2<4,\qquad
 \mathsf h(\eta)<0.89 .
 \end{aligned}
$$
Apply the [finite-place estimate with three factors in degree two](../asymmetric-sides/direct-height.md#3-the-logarithm-estimate)
to $(X^2-1)\pi^{2j}\eta^{2u}$ at the split prime $q$.
The exponents have absolute values below $5T$ and (1) is finite.
Since $q/\log q$ is increasing here,
$$
 T<\tfrac52\cdot 6\cdot10^{16}
              \frac{2^{33}}{33\log2}\,26\cdot4\cdot0.89\log(5T)
      <5.3\cdot10^{27}\log(5T).
$$
Thus $T<5\cdot10^{29}$ by monotonicity of $T/\log(5T)$ for
$T\ge2$ and $\log(25\cdot10^{29})<71$. In particular
$|j|,|u|<10^{30}$.

## 3. Enumeration and precision

Write $X=(c+w\sqrt2)/B$, conjugating everything if necessary
so $w>0$. Then $c,w$ are coprime,
$c^2-2w^2=B^2$, and $B<c<4B$. Indeed
$1<X<(\sqrt2+\sqrt3)(1+\sqrt2)<7.7$, so $2c/B=X+1/X<8$.
Also $v_p(w)=2g$ follows from $X-1/X=2w\sqrt2/B$.
The coprime positive integers $(c+B)/2,(c-B)/2$ have product
$w^2/2$. Consequently
$$
       c=r^2+2s^2,\quad B=|r^2-2s^2|,\quad w=2rs
$$
for positive coprime $r,s$ with $r$ odd. Either $r$ or $s$
has $p$-order $2g$ and the other is a unit. The verifier uses
both choices with $2r^2<5\cdot2^{33}$, $4s^2<5\cdot2^{33}$.
It sieves primes $1\bmod8$ below the cutoff by marking the
progressions $l^2+8l i$, $i\ge0$, for each odd prime $l$ up
to the square root. This suffices by considering the smallest
prime divisor. Higher powers of primes $1\bmod8$ are tabulated
separately.

For $m\ge1$ lift $\sqrt2$ from $-c/w\bmod q$ to $z$ modulo
$q^{2m}$. Evaluate $X=B/(c-wz)$ by unit division. Use the
[additive map and distance test](../asymmetric-sides/two-change-product.md#3-long-and-short-precisions)
at $q$. As $\lambda_m(-1)=0$, (1) implies
$$
  \lambda_m(\pi^2)(-j)+\lambda_m(\eta^2)(-u)
         \equiv\lambda_m(1-X^2)\pmod{q^m}
              \qquad(m+1\le 2\ell).
$$
Take the least $m_*$ with $q^{m_*}\ge2^{288}$.

* If $2\ell>m_*$, use $m=m_*$ with the cap $10^{30}$.
* Otherwise $q^{2\ell}<2^{321}$, so (2) gives
  $|j|,|u|<(642\log2+\log384+2\log128)/\log7+2<400$.
  Try successive $\ell\ge h+1$ with $m=2\ell-1$ and cap 400.
  Success also excludes every larger exponent in this short range.

If the short test does not exclude a trace, compare $\eta^{2u}$
directly with $(X^2-1)^{-1}\pi^{\pm2|j|}$ modulo $q^{2\ell}$,
then continue to the next exponent. With $b(d)$ denoting bit
length, (2) gives the safe upper bound
$$
 |j|\le\min\left(400,g+1+
          \left\lfloor\frac{4\ell b(q)+14}{b(p)-1}\right\rfloor\right).
$$
Start at $g+2$ with step two, using every integer $u$ from
$-|j|-1$ through $|j|+1$. There is no equality.

## 4. Reproduction

Use C++20 with a 64-bit signed long, assertions enabled and GMP.
The progression sieve stores one bit per odd number congruent
to one modulo eight. Its prime-power update multiplies numbers
below $2^{33}$ by factors below $2^{17}$. All loop indices and
the polynomial products in $r,s,A$ fit in signed longs.
The norm checks involving $c,w$ and the local calculations use GMP.
Run in this directory. The two builds cover $B<2^{32}$ and
$2^{32}<B<2^{33}$ respectively. OpenMP is optional.

~~~sh
g++ -std=c++20 -O3 -fopenmp agreement_23_product.cpp -o lower -lgmpxx -lgmp
g++ -std=c++20 -O3 -fopenmp -DUPPER_HALF agreement_23_product.cpp -o upper -lgmpxx -lgmp
OMP_NUM_THREADS=8 ./lower
OMP_NUM_THREADS=8 ./upper
~~~

The last lines are

~~~text
traces 7033173 direct 1
traces 6605647 direct 0
~~~

The counts include every admissible side power for each trace.
In total 13,638,820 tests and one direct comparison exclude the
entire range.
