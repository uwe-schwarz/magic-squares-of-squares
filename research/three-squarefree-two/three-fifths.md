# Counting full grids through the four sides

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $N_{\rm grid}(Y)$ count primitive magic squares of nine distinct
positive integer squares, with largest root at most $Y$. There are
no restrictions on prime factors. For $Y\ge3$,
$$
       \boxed{N_{\rm grid}(Y)\le Y^{3/5}\mathcal B(Y)},\qquad
       \mathcal B(Y)=\exp\!\left(O\!\left(
                 \frac{\log Y}{\log\log(3Y)}\right)\right).
$$
The same exponent applies with either of the two largest
[coefficient corner roots](../progression-extension/) as height
since $d<\sqrt2\,c$. The argument uses the four sides in that
order. For comparison, [seven roots alone](five-eighths.md)
give the exponent $5/8$. An independent
[bound from the surface](../surface-approach/salberger.md)
gives $3/8$ for full grids.

For a side joining roots $x,z$, write $D=(x,z)$. The key point
is that the gcd $E$ on the **opposite side** restricts the direction
of the primitive progression on the first side to at most
$4^{\omega(E)}$ classes modulo $E^2$.
Large $DE$ therefore limits the number of progressions. If both
such products are small, we can apply a different bound at one
of the four corners.

## 1. The incident estimates at any corner

Take **any** of the four corner roots as $x$, its two neighbors
as $z_1,z_2$ and its opposite as $z_3$. Use
$$
  z_1^2+z_2^2=x^2+z_3^2,\qquad 2y_i^2=x^2+z_i^2,\qquad
                 w_i=(\pm z_i+\sqrt2 y_i)/x .
$$
These seven roots are primitive. An odd prime dividing the four
corners divides all midpoints, and all roots are odd by parity.

The [fixed-denominator proof](ratios.md#1-three-types-of-genus-three-curves)
bounds the number of grids for a fixed value of $w_i$, $w_i/w_j$
or a nonunit $w_iw_j/w_k^2$ by $\mathcal B(Y)$. We spell out the
changes needed since $z_3$ may now exceed $x$.

* The curve for a fixed individual $w_i$ still has eight simple
  branch points. For a diagonal its constant $6+w_i^2+w_i^{-2}$
  exceeds eight. For a side the constant $4-4z_i^2/x^2$ avoids
  $0,4,-4$ by distinctness, positivity and irrationality of
  $\sqrt2$. The pair quotient and the two
  [nonunit models](count.md#1-eliminating-the-unshared-power)
  use only positivity, distinctness and their stated exclusions.
* Each $w_i$ and its inverse are $O(Y)$ at both real places.
  Denominators of the displayed expressions divide $x^4$.
  The integral models therefore have coefficients of size
  $Y^{O(1)}$ at both embeddings, as do their nonzero discriminants.
  This suffices for the same rank and uniform point bounds.
  Fixing finite orders leaves $O(\log(2Y))$ unit multiples in
  this range. All such factors are absorbed by $\mathcal B(Y)$.

Use the [notation and dyadic groups](determinant.md#1-the-supports-of-two-quotients)
$$
 x=RX,\quad R=\prod_{p^j\parallel x,\ j\ge2}p^j,\quad
 A=\operatorname{rad}(R),\quad X=P H_1 H_2 H_3 .
$$
Here $H_i$ is the product of simple primes of $x$ dividing
$z_i$, and $P$ consists of the remaining simple primes. Set
$H=\max H_i$ and $U=H_1H_2H_3/H$. The first bound in
[the estimate with free primes](determinant.md#4-a-gain-from-the-free-primes)
applies unchanged to the number $n$ in any such group,
$$
             n\le\mathcal B(Y)\,A\big(X^{3/5}+\sqrt P\, U\big).
                                                                    \tag{1}
$$
Indeed all order and congruence arguments there are local.
The balanced generator at $U$ is chosen independently of the
real sizes of the $w_i$. The remaining multiplier now has both
absolute values between $Y^{-O(1)}$ and $Y^{O(1)}$, costing
the logarithmic factor just noted. No hypothesis on the
relative sizes of the roots remains.

If $H_1H_2\le Y^{2/5}$, the side labels give
$$
        U/H = H_1H_2H_3/H^2
               \le H_1H_2/H\le\sqrt{H_1H_2}\le Y^{1/5}.
$$
As $A\le\sqrt R$, we have
$A\sqrt P\,U\le\sqrt{xU/H}\le Y^{3/5}$, and also
$AX^{3/5}\le Y^{3/5}$. This proves the desired estimate
whenever one corner has this small side product.

## 2. Opposite sides

Consider one side with endpoint roots $x,z$ and midpoint root $y$,
and let $r,s$ be the opposite side's endpoint roots. Write
$D=(x,z)$ and $E=(r,s)$. The two gcds are coprime, since a
common prime would divide all four corners. Also $(xz,E)=1$
by the corner relation, which gives
$$
                        x^2-z^2=\pm(r^2-s^2).
$$
Suppose $DE\ge Y^{2/5}$, naming the sides so that $D\ge E$.
We restrict $D,E$ to dyadic intervals. If $D\ge Y^{2/5}$,
the individual denominator of $(z+\sqrt2 y)/x$ is $x/D\le
Y^{3/5}$, giving the bound immediately by §1 and the elementary
[order count](ratios.md#1-three-types-of-genus-three-curves).

Otherwise $E\le D<Y^{2/5}$. Divide the progression by $D$ and
write $x'=x/D$, $z'=z/D$, $y'=y/D$. The odd roots $x',z'$ are
coprime. Consequently $(x'+z')/2$ and $(x'-z')/2$ are coprime
legs of a primitive Pythagorean triangle with hypotenuse $y'$.
Up to signs and interchange, the legs are
$$
            m^2-n^2,\quad 2mn,\qquad
            (m,n)=1,\quad m^2+n^2=y'\le Y/D .
$$
Thus $E^2\mid 8mn(m-n)(m+n)$. For every $p^e\parallel E$ the
prime is odd and at most one of these four linear factors is
divisible by $p$. One of them therefore vanishes modulo $p^{2e}$.
For fixed $E$ there are at most $4^{\omega(E)}\le\mathcal B(Y)$
choices of the indicated factors. In each choice the nonzero
determinant of any two distinct directions is divisible by $E^2$.
The [two-chart spacing argument](determinant.md#2-recovering-a-condition-at-the-omitted-primes)
bounds the number of directions by $O(1+Y/(DE^2))$ per choice.

Each direction fixes $z/x,y/x$ up to boundedly many choices
and hence gives at most $\mathcal B(Y)$ grids by §1. We sum
over possible **values of $E$ only**, keeping the dyadic
lower bound for $D$. The count in the two intervals is at most
$$
               \mathcal B(Y)\left(E+\frac{Y}{DE}\right)
                    \le\mathcal B(Y)\,Y^{3/5}.
$$
There are only logarithmically many intervals per parameter.

## 3. The four sides together

If either pair of opposite sides has gcd product at least
$Y^{2/5}$, §2 applies. Otherwise the product of all four side
gcds is below $Y^{4/5}$. The product, over the four corners,
of the two incident side gcds is the square of that number.
At some corner the two incident side gcds therefore have
product below $Y^{2/5}$. Their simple-prime parts $H_1,H_2$
satisfy the same bound, so §1 applies. Summing the dyadic
groups and the bounded choices of labels proves the result.
