# A partial side and a partial diagonal at a large corner

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
This argument uses the three progressions through one corner and no
height cutoff. It gives a restriction on which lines can agree at
both primes. The [combined height bound](../progression-extension/two-prime-height.md#2-the-mixed-case)
covers every possible pair of exponents.

The [individual bounds](../mixed-lines/mixed_individual.md) give
$n,m>20$ for all nine roots. Keeping the two local orders
separate [improves this to $n>21$](../mixed-lines/mixed_twenty_one.md).
The [congruence exclusion](agreement-12.md)
then rules out agreement of lines 1 and 2 at every height. Its
seven-root version assumes $2n-1\ge39$.

For agreement of lines 2 and 3, the [local test](agreement-23-product.md)
gives $B>2^{33}$ with seven roots. For nine roots the proposed
[lower slope bound](../mixed-lines/mixed_diagonal_56.md) and
[simultaneous residue test](agreement_23_range.md) give
$$
         B>2^{39},\qquad 56<m<2\cdot10^6,\qquad \ln\ln x<22.
$$
The [alternating height recurrence](agreement_23_ratio.md)
then gives $n>175$ and $0.8<k\log p/(\ell\log q)<1.21$.
The upper slope bound combines [distinct Taylor pairs](agreement_23_distinct.md)
with the finite exclusion, including [higher powers](agreement_23_power.md).
The [adjusted operator](agreement_23_large.md) provides the prior
height bound used in the test. The [genus-one reversal](agreement_23_side.md)
gives an independent refinement of that prior height bound.

## 1. The three patterns

When one power is shared in full, a
[full side](../full-mixed/) is excluded using seven roots, and a
[full diagonal](full-diagonal.md) using all nine. The arguments
below address two strictly partial powers.

Use a corner root $x=c$ or $d$ of a primitive proper grid in
coefficient order. Let $z_1,z_2$ be its neighbors, $z_3$ the
opposite root, and $y_i$ the midpoint roots. Assume
$$
 \begin{gathered}
 x^2+z_i^2=2y_i^2,\qquad z_1^2+z_2^2=x^2+z_3^2,\\
 x=PQ,\qquad P=p^k,\quad Q=q^\ell,\qquad
 A=p^g,\quad B=q^h,\quad 0<g<k,\quad 0<h<\ell,\\
 \gcd(x,z_1)=A,\qquad \gcd(x,z_2)=1,\qquad \gcd(x,z_3)=B ,
 \end{gathered}
$$
where $p,q$ are distinct primes. Put
$$
 L=P/A,\qquad H=Q/B,\qquad n=k/g,\qquad m=\ell/h .
$$
Recall the [corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner).
All roots are odd, $p,q\equiv\pm1\bmod8$, $z_3<x$ and
$z_i<\sqrt2 x$. Here $q\equiv1\bmod8$ since $-1$ is a
square modulo $q$ by the corner identity. Thus $q\ge17$.

Write $Z_i=\pm z_i$, $w_i=(Z_i+\sqrt2 y_i)/x$. These are positive
of norm $-1$. Orient all three to have positive orders at one
place over $p$, namely $k-g,k,k$. At a place over $q$ their
absolute orders are $\ell,\ell,\ell-h$. At either prime the
conjugate place reverses all three orders. All other finite
orders vanish. Say that two lines agree when their orders at
$q$ have the same sign in this orientation.

**Theorem.** The three lines cannot all agree.

* If 2 and 3 agree, then $n-1>7(m-1)/4$.
* If 1 and 2 agree, then $A>B^2$ and $m>4$. If also $n\ge m$,
  then $n$ is nonintegral. For $n=m$ two simultaneous prime-power
  congruences are necessary, given in §5.
  The [two-side refinement](two-sides.md) excludes all
  $n\ge m\ge93$, including nonintegral exponents.

Consequently if $n$ is an integer and
$1\le(n-1)/(m-1)\le7/4$, only agreement of 1 and 3 remains.
In particular this is so at **every equal integral exponent**
$n=m>1$. The signs of the orders in that case can be written
$$
                  (k-g,k,k),\qquad(\ell,-\ell,\ell-h).
$$
For this remaining pattern the [complex Padé estimate](complex-pade.md)
excludes $A\ge20000 B^2$ when $n$ is an integer at least 151
and $m\le n$.

For every rational $n=m>1$, without a sign assumption, the
[one-variable Runge bound](runge.md) gives $AB<2^{3400RD}$
where $R/D=2n-1$ in lowest terms. The
[weighted Laurent argument](weighted.md) gives a uniform
bound for $2n-1<1024$ independent of the denominator.

**Effective finiteness.** For every $n,m>1$ we obtain
$\log\log x<10^8$. Put $\tau=2n-1$ and $\nu=2m-1$.

* If 1 and 3 agree, use the [Laurent reduction](../mixed-bounded-i/)
  for $\min(\tau,\nu)<10^{12}$ and the
  [sixteen local expansions](mixed-jets.md) above that range.
* If 1 and 2 agree, use the [side estimate](../mixed-bounded-ii/)
  for $\tau<48$ and the [single-prime estimate](unbalanced.md)
  for $\tau\ge48$. These give $\log\log x<741$.
* If 2 and 3 agree, use the [four series](../mixed-bounded-iii/)
  for $m<1024$ and the [single-prime estimate](unbalanced.md)
  for $m\ge1024$. These give $\log\log x<434$.

**Estimates in smaller ranges.** Using the midpoint between $z_1,z_3$,
a [common expansion](common-branch.md) bounds $AB$ for agreement
of 1 and 3. The [asymmetric estimate](asymmetric.md) treats
agreement of 1 and 2 when $n<m$. A
[monomial section argument](toric.md) covers comparable
bounded exponents. Together with the [rational cubic](height.md)
these give, without a sign assumption,
$$
 \begin{array}{ll}
  \log\log x<753000
    &\text{if }n=m>1,\\
  \log\log x<1943000
    &\text{if }2|n-m|\le\rho/5,\\
  \log\log x<2310
    &\text{if }\rho<1024,\quad 2|n-m|\le\rho/2,
 \end{array}
 \qquad \rho=\min(2n-1,2m-1).
$$
All bounds allow arbitrary rational exponents in either ordering
and use natural logarithms. They leave open
the existence of solutions below them.

## 2. Two ratios and a signed norm

Orient lines 1 and 2 to agree at $q$, temporarily reversing
line 1 when necessary. For $t=w_2/w_1$ and $W=w_1w_2$ write
$$
             t=(u+v\sqrt2)/C,\qquad W=(u'+v'\sqrt2)/C'.
$$
Here the coordinates in each numerator are coprime integers,
$C=A$ or $P^2/A$ according as lines 1 and 2 originally agreed
or disagreed, and $CC'=x^2$. Indeed at each prime the two
denominator exponents are the sum and absolute difference of
the two absolute orders. At a prime of the denominator one
place has order zero after clearing it. Hence
$$
 u^2-2v^2=C^2,\qquad C<u<3C,\qquad
 uu'=2x^2+z_3^2,\qquad v_q(u)=2h .                              \tag{1}
$$
The upper bound follows from
$2y_1y_2+z_1z_2\le x^2+z_1^2+z_2^2<3x^2$.
The product follows by taking real parts, meaning the rational
coefficients, and $q\nmid u'$ since $q\mid C'$.

In fact
$$
                              C>B^2.                             \tag{2}
$$
To see this, $u$ is odd. The coprime positive integers
$(u+C)/2,(u-C)/2$ have product $v^2/2$, with $v$ even, so
one is a square and the other twice a square. Thus
$u=r^2+2s^2$, $C=|r^2-2s^2|$ with coprime nonzero integers
$r,s$. If $u=B^2$, primitivity and unique factorization in
$\mathbf Z[\sqrt{-2}]$ give
$$
     r=\pm(a^2-2b^2),\qquad |s|=2|ab|,\qquad B=a^2+2b^2 .
$$
Indeed this ring is norm Euclidean by rounding both coordinates,
and $r+s\sqrt{-2}$ is supported on just one of the two primes
above $q$, to an even order. It follows that
$$
                         C=|(B-4ab)(B+4ab)|.
$$
The two factors are coprime, since $B$ is odd and $q\nmid ab$.
As $C$ is a prime power, $C=2B\pm1$. This contradicts
$B^2<3C$ for $B\ge17$. Thus $u\ge3B^2$, proving (2).

Next orient 2 and 3 to agree at $p$. The same
[ratio calculation](../side-agreement/README.md#2-the-small-ratio)
with $w_2/w_3=(u_0+v_0\sqrt2)/C_0$ gives
$$
  A^4<\frac{1+\sqrt6+\sqrt2}{2}\, C_0
          <\frac{100}{41} C_0,\qquad
 C_0=\begin{cases}B&\text{if 2 and 3 agree},\\
                    Q^2/B&\text{otherwise}.\end{cases}          \tag{3}
$$
In detail $u_0/C_0<\sqrt6+\sqrt2$ and $v_p(v_0)=2g$ by
$2(Z_2y_3+Z_3y_2)(Z_2y_3-Z_3y_2)=x^2(x^2-z_1^2)$.
One of $(u_0\pm C_0)/2$ is divisible by $A^4$.

We will use the [signed norm estimate](../side-agreement/README.md#1-the-signed-norm).
For any choice of inversions,
$$
 T=w_1^{\pm2}+w_2^{\pm2}-w_3^{\pm2},\qquad
 \operatorname{Tr} T=6,\qquad -63<\operatorname{Nm} T\le9 .
$$
If all three agree, taking all positive orders over $p,q$ gives
a nonzero integral norm divisible by $L^2 H^2$, impossible.
In the two cases below the orders of $T$ at one conjugate pair
are $2v(J),0$ and at the other $-2v(K),-2v(K)$, where $J,K$
are powers of the respective primes. As in that estimate,
$$
 \begin{aligned}
 K^2T&=3K^2+2\sqrt2 Y,\qquad
             9K^4-8Y^2=cJ^2,\qquad Y,c\in\mathbf Z,\quad Y\text{ odd},\\
 c=1&\ \Longrightarrow\ J<3K^2,\quad
                  \text{the prime of }K\text{ is }1\bmod8,\\
 c\ne1&\ \Longrightarrow\ J<\sqrt{63/47}\,K^2<6K^2/5 .
 \end{aligned}                                                    \tag{4}
$$
Here $c\equiv1\bmod16$, and $-15,-31$ are excluded at 3.

## 3. Agreement of 2 and 3

Take the order row $(-\ell,\ell,\ell-h)$ and
$T=w_1^{-2}+w_2^2-w_3^2$. The unique minima at $q$ and $p$
and the trace give (4) with $J=H$, $K=L$. By (2) and (3),
$$
         \frac{41}{100} A^4<B,\qquad B^2<P^2/A.
$$
Writing $r=k-g$ gives $p^{7g-2r}<(100/41)^2<7$, so $r\ge4$.
If $n-1\le7(m-1)/4$, then
$$
 \frac{H}{L^2}>
 \left(\left(\frac{41}{100}\right)^4p^2\right)^{r/7}.
$$
This is greater than 3 for $p\ge17$ and greater than $6/5$
for $p=7$, when $c=1$ is impossible. This contradicts (4).

## 4. Agreement of 1 and 2

Now $C=A$, so $A>B^2$ by (2). By (3),
$B^8<A^4<(100/41)B^{2m-1}$, giving $m>4$. Choose the row
$(\ell,\ell,-\ell+h)$ and $T=w_1^2+w_2^2-w_3^2$. Its unique
minima at $p$ and $q$ give (4) with $J=L$, $K=H$.

Suppose $n\ge m$. Set $d=n-1$ and
$$
          X=A/B^2,\qquad S=L/H^2=X^d B^{2(n-m)} .
$$
We have $1<X^d\le S<3$ and $d>3$, so $X<3^{1/3}$.
The odd integer $u/B^2$ lies in $[3,3X)$, hence equals 3.

In fact $c=1$. Otherwise $X<6/5$ by (4), giving
$$
             (2y_1y_2-Z_1Z_2)/x^2=u/A=3/X>5/2 .
$$
Since $2y_1y_2<2x^2$, the signs of $Z_1,Z_2$ are opposite and
$z_1z_2>x^2/2$. Each $z_i y_i$ on the two sides now lies
between $x^2/4$ and $\sqrt3 x^2$, while $z_3y_3<x^2$.
Thus $|Z_1y_1+Z_2y_2-Z_3y_3|/x^2<\sqrt3+3/4$, implying
$\operatorname{Nm}T>-47$. By (4) this excludes every negative
$c$, since $S>1$ and negative $c$ are at most $-47$.
Positive $c\ne1$ are at least 17, also impossible.

Write $d=R/D$ in lowest terms. Invert the three $w_i$ together
and switch the places if necessary to have $t>1$. The elements
$$
                 \xi=At,\qquad E=H^2 T
$$
are totally positive, of norms $A^2,L^2$, respectively. The ideals
of $\xi^R$ and $E^D$ agree, both supported on the chosen place
over $p$ to order $2gR$. Hence with $\lambda=1+\sqrt2$,
$$
                    E^D=\lambda^{-2j}\xi^R,\qquad j\in\mathbf Z. \tag{5}
$$
Modulo 3 each of $\xi,E,\lambda^2$ is a nonzero multiple of
$\sqrt2$, by its real part and norm. Thus
$$
                        R-j\equiv D\pmod2.                       \tag{6}
$$

On the other hand set $f(a)=\operatorname{arcosh}(3e^{-a})$,
$\alpha=f(0)=2\log\lambda$, $\mu=f(\log X)=\log t$ and
$\nu=f(\log S)=|\log(E/L)|$. Equation (5) gives
$D\nu=|R\mu-j\alpha|$. The function $f$ is strictly decreasing
and strictly concave on $[0,\log 3)$, since
$f'(a)=-(1-e^{2a}/9)^{-1/2}$. As $d>1$,
$$
 D\nu\le D f(d\log X)<D\alpha-R(\alpha-\mu).
$$
It follows that
$$
                    |R-j|<D .                                   \tag{7}
$$
Indeed write $(R-j)\alpha=(R\mu-j\alpha)+R(\alpha-\mu)$
and apply the triangle inequality. This contradicts (6) if
$D=1$, proving the second assertion of the theorem.

## 5. Equal nonintegral exponents in §4

If $n=m$ in §4, both $g$ and $h$ are multiples of $D\ge2$.
Set $A_0=p^{g/D}$ and $B_0=q^{h/D}$. Then
$$
               1<(A_0/B_0^2)^R=S<3.
$$
Since $A_0\ge B_0^2+2$,
$R<(\log 3)(B_0^2+2)/2$ by $\log(1+s)>s/(1+s)$.
As $R>3D$ and $B_0\ge17$, this gives
$$
                  0<j<R+D<B_0^2<A_0 .                           \tag{8}
$$

**Necessary congruences.** In the rings
$\mathbf Z[\sqrt2]$ and $\mathbf Z[\sqrt{-2},1/3]$, respectively,
$$
 \begin{aligned}
 (-\lambda^4)^{q-1}
      &\equiv1\pmod{q^{\,2h-2h/D+1}},\\
 \left(\frac{7+4\sqrt{-2}}9\right)^{p-(-2/p)}
      &\equiv1\pmod{p^{\,g-g/D+1}} .
 \end{aligned}                                                    \tag{9}
$$
The exponents in the moduli are at least three and two.
Here $(-2/p)$ denotes the Legendre symbol.

Indeed the real coefficients of $\xi,E$ are $3B^2,3H^2$,
both divisible by $q^{2h}$ since $m>4$. Dividing (5) by
its conjugate and using (6) gives
$(-\lambda^4)^j\equiv1\bmod q^{2h}$. The base has order
dividing $q-1$ modulo $q$, and $v_q(j)<2h/D$ by (8).
Lifting the exponent gives the first congruence.

For the second, apply the decomposition used in (2) to both
norm equations in §4. There are primitive elements
$\beta,\beta'$ of $\mathbf Z[\sqrt{-2}]$ with
$$
 \operatorname{Nm}\beta=3B^2,\quad
 \operatorname{Nm}\beta'=3H^2,\qquad
 \operatorname{Re}(\beta^2)=\pm A,\quad
 \operatorname{Re}((\beta')^2)=\pm L .
$$
Conjugate $\beta'$ if necessary so their support over $q$
is at the same place. Put $b=\beta/\bar\beta$,
$b'=\beta'/\bar\beta'$ and
$\gamma=(1+\sqrt{-2})/(1-\sqrt{-2})$. Then
$$
               b^R/(b')^D=\pm\gamma^{\pm R\pm D}
$$
because the orders at $q$ cancel and each element on the left
before taking powers has orders $1,-1$ over 3 in some order.
The only units of this imaginary quadratic ring are $\pm1$.
Since $b^2,(b')^2\equiv-1\bmod p^g$, squaring shows
$$
                (-\gamma^2)^{R\pm D}\equiv1\bmod p^g .
$$
Now $-\gamma^2=(7+4\sqrt{-2})/9$ has norm one, so its
order modulo $p$ divides $p-(-2/p)$ by Frobenius. By (8)
we have $v_p(R\pm D)<g/D$. This proves the second congruence.

Both lifting steps use only the binomial expansion. At an odd
unramified prime $l$, raising an element congruent to one modulo
$l$ to the $j$th power adds $v_l(j)$ to the order of its
difference from one. Apply this to the base raised to its order
in the residue ring. These necessary congruences do not exclude
all nonintegral exponents.
