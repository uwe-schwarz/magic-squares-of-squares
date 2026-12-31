# A lower bound on the product of two partial side gcds

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [seven-root hypotheses](README.md) with $p^kq^\ell=x$,
$A=p^g>B=q^h$, $0<g<k$, $0<h<\ell$. Assume **two sign changes**
in the terminology of [the order table](README.md#1-separating-the-two-supports).
Write $\rho=2k/g-1$ and $\sigma=2\ell/h-1$.

**Theorem.** We have $AB>2^{28}$ with no restrictions on the two
ratios beyond the stated hypotheses.

## 1. A local unit relation

Suppose $D=AB<2^{28}$. Equality is impossible by oddness. Use
$X=w_1/w_2$, $u=1/(w_1w_3)$, $v=w_2/w_3$. The three elements
are positive of norm one, and their orders at chosen places above
$p,q$ are $(g,\rho g,0)$ and $(h,0,\sigma h)$ respectively.
The opposite orders are negated and there is no other finite
support. Put $\eta=3+2\sqrt2$. We have
$$
   \eta^{-1}<X<\eta,\qquad 1/8<v<8 .
$$
Indeed $X+1/X<6$ follows from $z_1^2+z_2^2<2x^2$ and the
midpoint equations. Also $v$ and its inverse are bounded above
by $(\sqrt2+\sqrt3)(1+\sqrt2)<8$.

At the chosen place above $p$ the surface equation gives
$$
  (1+X^2)v^2-1=6Xuv-(1+X^2-X^2v^2)u^2 .
$$
The first term on the right has order $2k$ and the second
has higher order since $\rho>1$. In particular
$$
                      (1+X^2)v^2\equiv1\bmod p^{2k}.           \tag{1}
$$
This congruence is in the split completion. If $\pi_q$ is a
positive norm-one element with orders $1,-1$ in either order
above $q$, no other finite support and $1<\pi_q<\eta$, then
$$
      v=\pi_q^j\eta^t,\qquad |j|=2\ell-h,\quad |t|<|j|+2 .
$$
Indeed the remaining positive norm-one unit is a power of
$\eta$, as in [the unit argument](direct-height.md#2-a-product-at-the-opposite-prime).

Write $L=\log x$ with natural logarithms. We use two earlier
estimates for seven roots.

* The [weighted height bound](weighted-height.md) gives
  $L<10^{29}\log 10$. Thus $|j|,|t|<2L/\log 7+2<10^{30}$.
* The [elementary norm bound](direct-height.md#1-sizes-of-the-two-prime-powers)
  gives
  $$
           2L\le6k\log p+2\log B+18 .                          \tag{2}
  $$
  Hence if $p^{2k}<2^{316}$, then
  $$
       |j|,|t|<\frac{(3\cdot316+28)\log 2+18}{\log7}+2<400,
  $$
  since $B^2<D<2^{28}$.

## 2. Four possible ratios per pair

The [verifier](two_change_product.cpp) sieves split prime powers
$R=r^a$ up to $\lfloor(2^{28}-1)/7\rfloor$, since the other
power is at least seven. It checks a generator
$$
 \pi_R=(c_R+w_R\sqrt2)/R,\quad R<c_R<3R,\quad w_R>0,\quad
 c_R^2-2w_R^2=R^2,\quad \gcd(c_R,R)=1 .
$$
Thus the orders are $a,-a$ above $r$ in some order, and
$1<\pi_R<\eta$. The search uses
$R=|b^2-2d^2|$, $c_R=b^2+2d^2$, $w_R=2bd$.
Only the verified identities and inequalities are needed, since
a generator is found for every power on the list.

For each pair $A>B$ with distinct underlying primes and
$AB<2^{28}$, conjugate all three elements and places together
if necessary so that $X$ has the same orders at $p$ as $\pi_A$.
After matching orders also at $q$, the quotient by the two
generators is a positive norm-one unit. Consequently
$$
      X=\pi_A\pi_B^{\pm1}\eta^i,\qquad -2\le i\le1 .           \tag{3}
$$
Indeed before adjustment the product is between $\eta^{-1}$
and $\eta^2$. The checker keeps $X=(c+w\sqrt2)/D$ with $c<3D$
and verifies $c>D$, $c^2-2w^2=D^2$ and $\gcd(c,D)=1$.
This gives four ratios per pair. The generator for the
congruence (1) is the separately verified $\pi_q$ at exponent
one, independently of the sign in (3).

## 3. Long and short precisions

For an integer $m\ge1$ put $P=p^m$. At the chosen place define
for units $z$
$$
    \lambda_m(z)=\frac{z^{(p-1)p^{m-1}}-1}{P}\pmod P.
$$
Fermat's theorem followed by $m-1$ successive $p$-th powers
shows that the numerator is divisible by $P$. The map is
additive on products, by multiplying two terms of the form
$1+Pa$ modulo $P^2$. It vanishes on $1+p^{m+1}\mathbf Z_p$
since the powers send this group into $1+P^2\mathbf Z_p$.
Thus whenever $m+1\le 2k$, (1) implies
$$
    aJ+bT\equiv y\bmod P,\qquad
    a=\lambda_m(\pi_q^2),\quad b=\lambda_m(\eta^2),\quad
    y=\lambda_m(1+X^2),\quad (J,T)=(-j,-t).                    \tag{4}
$$
To work modulo $P^2$, lift $\sqrt2$ from $-c_A/w_A\bmod p$
by Newton iteration. The verifier checks the square of the
lift $z$ and the sign modulo $p$. Use $X=D/(c-wz)$, dividing
only by a unit.

If $\gcd(a,b,P)$ does not divide $y$, discard that possibility.
Otherwise divide by the gcd and denote the reduced modulus by
$M$. The verifier checks $M>1$. Since it is a prime power,
after interchanging the variables if needed the new second
coefficient is invertible. Normalize to
$\alpha J+T\equiv \beta\bmod M$. The Euclidean algorithm
provides $r,s$ with $s\alpha\equiv r\bmod M$, checked directly.
For a cap $C$ on $|J|,|T|$, the sufficient exclusion test is
$$
                  \min_{n\in\mathbf Z}|s\beta-nM|>
                                  (|r|+|s|)C .                \tag{5}
$$
Indeed the minimum cannot exceed $|rJ+sT|$ if (4) holds.

Take the least $m_*$ with $p^{m_*}\ge2^{288}$.

* For $2k>m_*$ use (4) with $m=m_*$ and cap $10^{30}$.
* For $2k\le m_*$ we have $p^{2k}\le p^{m_*}<2^{288}p<2^{316}$
  and use the cap 400. Start at $k_0=\lceil3g/2\rceil$ by the
  [partial-side bound](../progression-extension/partial.md).
  For each successive possible $k$ use $m=2k-1$.
  If the test succeeds, it also excludes every larger $k$
  in this short range with the same cap.

When the short test is inconclusive, check (1) directly for
that $k$ and continue. Both signs of $j$ occur in this test.
Its magnitude starts at $h+2$ and increases by two.
Subtract $2k\log p$ from (2) to get
$$
             |j|\log q\le 4k\log p+h\log q+18 .
$$
Thus an integer upper bound for $|j|$ is
$$
  \min\left(400,h+1+
    \left\lfloor\frac{4k\,b(p)+27}{b(q)-1}\right\rfloor\right),
    \qquad b(v)=\lfloor\log_2 v\rfloor+1.
$$
For each magnitude test all $-|j|-1\le t\le |j|+1$.
The verifier compares $\eta^{2t}$ with both values of
$(1+X^2)^{-1}\pi_q^{\pm2|j|}$ modulo $p^{2k}$.
No equality occurs. This exhausts (1).

## 4. Reproduction

The verifier uses GMP for the congruences and requires a
64-bit signed long. In the sieve, all prime powers and products
before a cutoff test are bounded by the square of the sieve
limit. The preliminary generator search has $b^2,2d^2$ at most
twice that limit. The adjustments in (3) and their intermediates
use at most four factors of $\eta$ in either embedding, even
including the final unused update. Their numerator coordinates
are below $2^{12}D$ in absolute value. All these operations fit
the stated type. The final norm check for the trace uses GMP
to allow the [larger product intervals](two-change-interval.md).

Compile with assertions enabled from the repository root.
OpenMP is optional. The executable verifies every pair
independently, without a generated coefficient file.

~~~sh
g++ -O3 -std=c++20 -fopenmp research/asymmetric-sides/two_change_product.cpp -o two_change_product -lgmpxx -lgmp
OMP_NUM_THREADS=8 ./two_change_product
~~~

The verifier prints

~~~
prime-power pairs 7457014 traces 29828056 direct checks 4396
~~~

There are no survivors. The last count includes one check for
each trace and short exponent for which (5) alone did not suffice.
