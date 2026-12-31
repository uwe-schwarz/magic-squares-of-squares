# A prime-power corner must be the least one

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
It uses no search, height cutoff or assumptions on the center primes.

In a primitive magic square of nine distinct positive integer squares,
arrange the entries as $E+iA+jB$, $i,j\in\{-1,0,1\}$. Its four corners
in this order are the four side midpoints in the magic square.
Write their positive integer roots in increasing order as
$$
                         a<b<c<d .
$$

**Theorem.** Each of $b,c,d$ has at least two distinct prime divisors.
Only $a$, the root of the least entry of the whole square, could be
a prime power. The [prime corner theorem](../progression-descent/prime-corner.md)
further requires exponent at least two in that case.

The [two-prime theorem](two-primes.md) goes further at $c,d$.
If either has just two distinct prime divisors, a prime power
must occur **partly** in one of its three progression gcds.
Moreover, [neither prime power can occur in full](no-whole-power.md).
Thus both primes still divide the quotient by all three gcds.
For such a root the [sum of the two exponents](no-whole-power.md#two-consequences-for-multiplicities)
is at least **43**. Equality leaves only the pairs $(42,1)$ and
$(22,21)$ up to exchange. If only one prime is shared, it must
occur [on the diagonal](../single-side/lifts.md), with
[exponent at least 42 in the root](../diagonal-series/forty.md).
There is now [an effective upper bound](two-prime-height.md)
$\log\log x<780$ for all remaining ways of sharing primes, including
arbitrary unequal exponents. This does not decide existence.

With **any number** of primes, if the product of the three
incident gcds equals $x=c$ or $d$, then $x$ has
[at least five distinct prime divisors](four-whole.md).
Even without full coverage the same argument gives
$x<19(x/G)^5$ if the product $G$ has at most three distinct primes.

If $x$ has just three distinct prime divisors with $7\parallel x$,
[at least two primes are shared](../three-squarefree-one/#4-arbitrary-exponents-away-from-seven).
For squarefree $x=7qr$, the [other shared prime](../three-squarefree-two/)
has to be on the diagonal. With three primes and arbitrary exponents,
the [number of grids](../three-squarefree-two/all-three.md)
with $x\le Y$ is $O_\epsilon(Y^{1/3+\epsilon})$.
Even with no condition on the prime divisors, the
[number of primitive septuples](../three-squarefree-two/five-eighths.md)
of incident roots is $O_\epsilon(Y^{5/8+\epsilon})$.
Requiring both other midpoints gives
[$O_\epsilon(Y^{3/5+\epsilon})$ full grids](../three-squarefree-two/three-fifths.md)
by the opposite sides, and
[$O_\epsilon(Y^{3/8+\epsilon})$](../surface-approach/salberger.md)
by the geometry of the surface.
At each of the four corners the quotient by the two side gcds is
[$\pm1$ modulo 24](../three-primitive-characters/all-gcds.md#1-results).

For $x=p^kq^\ell$ at either of these two corners, write $G_1,G_2$
for its gcds with the two neighbors, $G_3$ for the gcd with its
opposite. The following restrictions concern the remaining cases.

* If $G_1=p^g,\ G_2=q^h$ with $0<g<k,\ 0<h<\ell$, then the larger
  of $g/k,h/\ell$ is **strictly greater than six fifths** of the
  smaller. The [separation proof](../paired-pade/separation.md)
  treats all rational shares, with no bound on their denominators.
  [Sign alignment](../side-agreement/) and a
  [finite obstruction](../pair-local/) apply to additional cases.
  Even for [seven roots](../asymmetric-sides/) the
  [two-gap argument](../asymmetric-sides/finiteness.md)
  gives finiteness for all shares together. The
  [effective argument](../asymmetric-sides/height.md) gives
  $\log\log x<10^{10}$. Christian's
  [weighted four-row argument](../asymmetric-sides/weighted-height.md)
  sharpens this to $x<10^{10^{29}}$. Moreover
  [at least one share is below one twentieth](twentieth.md).
  The [one-change exclusion](../asymmetric-sides/one-change.md)
  makes the [two-ninths bound](both-sides.md) apply to both shares.
  The [combined interval](../asymmetric-sides/two-change-interval.md)
  gives $2^{31}<p^gq^h<2^{78}$ and $x<10^{6800}$.
  Together with the [strip through 83](../asymmetric-sides/eighty-strip.md)
  this gives $\max(g/k,h/\ell)<1/42$, so $k+\ell\ge86$.
  A [partial and a full power](../full-side-pair/)
  on different sides are impossible, again using just seven roots.
* For a partial side and a partial diagonal the
  [sign restrictions](../side-diagonal/) and
  [rational cubics](../side-diagonal/height.md) give effective
  finiteness for comparable large ratios. A
  [monomial section argument](../side-diagonal/toric.md) makes
  this uniform whenever the larger of $2k/g-1,2\ell/h-1$ is
  at most six fifths of the smaller.
  The [three sign cases](two-prime-height.md#2-the-mixed-case)
  together cover **all** ratios. Both shares must be
  [below one twentieth](../mixed-lines/), and the
  [side share is below one twenty-first](../mixed-lines/mixed_twenty_one.md).
  Agreement of the two sides is [excluded](../side-diagonal/agreement-12.md).
  If the primitive side and diagonal agree, the stronger bounds
  [$k>175g$ and $\ell>56h$](../side-diagonal/) give $k+\ell\ge233$.
* With only one nontrivial gcd, a side carrying just $p^g$ obeys
  [two exponent inequalities](partial-side.md). The
  [reciprocal determinant](../single-side/) strengthens them to
  $6g<k$ and $p^g<10^6$. The [elliptic exclusions](../single-side/classes.md)
  and the [height bound](../single-height/) give
  $p^g\ge71$ and effective finiteness. A [two-exponent
  calculation](../single-side/lifts.md) then excludes this side.
  For a diagonal the
  [two other midpoints](../diagonal-series/) give $15g<k$ for
  both signs of the [diagonal factorization](../partial-diagonal/).
  A [four-term truncation](../diagonal-series/height.md) then
  gives effective finiteness for that diagonal. A
  [common argument for both locations](../single-height/)
  gives $\log\log x<150$ for a side and $<500$ for a diagonal.
  For a single shared diagonal power the [shifted exponent sieve](../single-side/diagonal-lifts.md)
  gives $p^g>10^8$. The [next two forms](../diagonal-series/longer.md)
  and [one longer interval](../diagonal-series/forty.md) yield $83g<2k$.
  If the [same gcd carries both primes](../partial-double-support/),
  both shares are below one twentieth, whether on
  [a side](../partial-double-support/side-slopes/high.md) or
  [a diagonal](../partial-double-support/diagonal-strips.md).
  In either case [one share is below $1/64$](../partial-double-support/common-interval.md).
  On a side we then have [a bound of $\log\log x<600$](../double-series/height.md)
  using just seven roots. On a diagonal the [two evaluation points](../diagonal-jets/quotient.md)
  give $\log\log x<780$ with one more midpoint. This covers
  every instance of a single nontrivial gcd.
* For equal shares, the [reciprocal curves](../third-pair/) give
  an independent exclusion of $1/3$. For $1/5$ the
  [genus-eight calculation](../fifth-pair/) determines every
  rational point on the auxiliary curve and proves rank six
  for its Jacobian. The curve for $1/7$ has
  [at least seven independent directions](../seventh-directions/)
  and [explicit local descent images](../seventh-pair/). A
  reciprocal pair there would force rank at least nine.

Here is the more general obstruction. Choose any corner root $x$,
write $z_1,z_2$ for its neighbors and $z_3$ for its opposite, and let
$y_j$ be the root at the midpoint of the corresponding pair. Put
$$
 x^2+z_j^2=2y_j^2,\quad z_1^2+z_2^2=x^2+z_3^2,\qquad
 G_j=\gcd(x,z_j,y_j).
$$
For each $p^k\parallel x$ and $g_j=v_p(G_j)<k$, the ratio of
$z_j/p^{g_j}$ to $y_j/p^{g_j}$ is one of the two square roots of 2
modulo $p$. Suppose that

1. at least two of the three $G_j$ are one, and
2. there are fixed signs $\varepsilon_j=\pm1$ such that at every
   $p\mid x$ the ratios just described, multiplied by their respective
   $\varepsilon_j$, coincide. Omit ratios with $g_j=k$.

Then $x=a$. In fact hypothesis 2 alone forces $x\in\{a,b\}$
and a product of two gcds at most seven suffices in hypothesis 1.
These tests allow any number of prime factors in $x$. In
particular, both hypotheses hold automatically for a prime power, by
the local facts below.

## 1. The gap between the two largest roots

The opposite pairs are $(a,d)$ and $(b,c)$, so
$d^2-c^2=b^2-a^2$. There is a midpoint root $s$ with
$2s^2=c^2+d^2$. All roots are odd by the opposite-pair equations
modulo four and primitivity. Hence $2s-c-d$ is a positive even integer,
since $(2s)^2-(c+d)^2=(d-c)^2>0$. It follows that
$$
 (d-c)^2=(2s-c-d)(2s+c+d)>4(c+d).
$$
Since $d^2<2c^2$, we get
$$
 b^4>(d^2-c^2)^2>4(c+d)^3>(10+7\sqrt2)d^3.                  \tag{1}
$$
Thus every corner except the least satisfies $x^4>19d^3$.
In particular the greatest entry is less than
$(b^4/(10+7\sqrt2))^{2/3}$, independently of either hypothesis.

## 2. A signed norm at a corner

The $G_j$ are pairwise coprime. An odd prime dividing two would
divide all four corner roots by the corner identity, hence all
midpoint roots and the entire grid. So every $p\mid x$ has at least
two primitive lines locally. On any line with $g_j<k$, division of
the midpoint equation by $p^{2g_j}$ gives the stated ratio, with
both reduced coordinates units. Thus $p\equiv\pm1\bmod8$ and
$p\ge7$.

For any choice of signs put
$$
 v_j=\varepsilon_j z_j+\sqrt2 y_j,\qquad
 (s_1,s_2,s_3)=(1,1,-1),\qquad
 H=\sum_j s_j v_j^2=3x^2+2\sqrt2\,Y,\quad
 Y=\sum_j s_j\varepsilon_j z_jy_j.
$$
As $v_j\bar v_j=-x^2$, the two orders of $v_j$ in
$\mathbb Z[\sqrt2]$ at the primes above $p$ are $2k-g_j,g_j$.
For $g_j<k$ the larger order occurs where $v_j/p^{g_j}$
vanishes modulo the prime. For $g_j=k$ both orders are $k$.
This also follows by evaluating at the two lifts of $\sqrt2$
in $\mathbb Z_p$.

If the signed ratios coincide at $p$, choose the common place of
larger order. With $g=\max_j g_j$, the order of $H$ there is at
least $4k-2g\ge2k$. Its order at the other place is at least $2k$
by $H+\bar H=6x^2$. Consequently
$$
             p^{6k-2g}\mid N,\qquad N=H\bar H=9x^4-8Y^2.       \tag{2}
$$
The integer $N$ is nonzero since $x$ is odd. Also $|Y|\le3d^2$,
so $|N|\le72d^4$. If the ratios coincide at every prime as in
hypothesis 2, with $G=G_1G_2G_3$ this yields
$$
                    x^6/G^2\le72d^4.                           \tag{3}
$$

## 3. A trace bounds the exceptional gcd

Choose the two primitive lines $i,j$ in hypothesis 1 and let $t$
be the remaining one. Then $G=G_t$. The two elements $v_i,v_j$
have identical orders at every finite place, by hypothesis 2 and
their norms. Therefore
$$
 \alpha=v_i/v_j=A_0+B_0\sqrt2,\qquad A_0,B_0\in\mathbb Z,
 \qquad A_0^2-2B_0^2=1 .
$$
Both elements are positive, and $\alpha\ne1$ because the corner
roots differ. In particular $0<|B_0|<A_0$.

Write $\xi=v_i v_j=L+M\sqrt2$. At every $p\mid x$ its orders
are $4k,0$. Thus neither $L$ nor $M$ is divisible by $p$.
Taking the trace of
$$
 s_i v_i^2+s_j v_j^2=(s_i\alpha+s_j\alpha^{-1})\xi
                     =H-s_t v_t^2
$$
gives $4s_i A_0L$ for $s_i=s_j$ and $8s_i B_0M$ for $s_i=-s_j$.
The right hand trace $6x^2-2s_t(2z_t^2+x^2)$ is divisible by $G^2$.
Since $G$ is odd and divides $x$, we get $G^2\mid A_0$ or
$G^2\mid B_0$, respectively. This includes a whole prime power
of $x$ in $G$.

Set $h=d/x\ge1$, $w=h+\sqrt{1+h^2}$. Both $v_i/x$ and $v_j/x$
are in $[1/w,w]$, including negative choices of the endpoint sign.
It follows that
$$
             G^2\le A_0=\frac{\alpha+\alpha^{-1}}2
                    \le\frac{w^2+w^{-2}}2=1+2h^2\le3h^2 .
$$
Combining this with (3) gives $x^8\le216d^6$, or
$$
                         x^4\le6\sqrt6\,d^3<15d^3.             \tag{4}
$$
Comparison with (1) proves the theorem. The argument for the
three larger roots is independent of the earlier
[one-step](../progression-descent/one-step.md) and
[adjacent-corner](../progression-descent/adjacent.md) results.

### An integer-only derivation

[Christian (keeperxy)](https://github.com/keeperxy) independently
checked these constants and supplied the following shorter modular
route on 2026-12-31. Take $Z_j=\varepsilon_j z_j$. Under hypothesis 2
the Chinese remainder theorem gives $R^2\equiv2\bmod x^4$ with
$$
              Z_j\equiv R y_j \pmod{x^2/G_j}.
$$
Indeed, lift the common ratio at each $p$ and factor
$(Z_j-Ry_j)(Z_j+Ry_j)$ after removing $p^{2g_j}$ from the
product. The second factor after division by $p^{g_j}$ is a
unit if $g_j<k$. The congruence is automatic for $g_j=k$.
Summing $s_j(Z_j-Ry_j)^2$ gives
$3x^2-2RY\equiv0\bmod x^4/G^2$. Thus $J=Y/x^2$ is integral
and $(x/G)^2\mid9-8J^2$.

On the two primitive lines take
$$
 U=\frac{2y_i y_j-Z_i Z_j}{x^2},\qquad
 V=\frac{Z_i y_j-Z_j y_i}{x^2}.
$$
Both are integers by the congruences. They satisfy $U^2-2V^2=1$
and $V\ne0$ since the endpoints are distinct. Direct expansion gives
$$
 (2y_i y_j+Z_i Z_j)U=x^2+z_i^2+z_j^2,\qquad
 2(Z_i y_j+Z_j y_i)V=z_i^2-z_j^2 .
$$
Both coefficients on the left are units modulo $x$.
If $t=3$ the first right hand side is $2x^2+z_3^2$. Otherwise
the second one is $\pm(x^2-z_t^2)$. In the respective cases
$G^2$ divides $U$ or $V$. Since $0<|V|<U\le3d^2/x^2$,
this gives (4) directly.

## 4. How much alignment is possible?

Suppose hypothesis 2 holds and put $J=Y/x^2$, an odd integer by
§§2–3. We claim $|J|\ge3$. To see this, take
$f(u)=\sqrt{u(x^2+u)/2}$. Each $z_j y_j$ equals $f(z_j^2)$,
and $f(x^2)=x^2$. Thus $J=\pm1$ would give a partition of the
four values of $f$ at the corner squares into two equal sums.
But $f$ is strictly increasing and strictly concave on $u>0$,
with $f(0)=0$. This rules out one against three since
$f(d^2)<f(b^2+c^2)<f(b^2)+f(c^2)$. For two against two only
the outside pair against the inside pair could work by ordering.
Strict concavity gives $f(a^2)+f(d^2)<f(b^2)+f(c^2)$.

By Cauchy–Schwarz,
$$
  Y^2\le (x^2+2z_3^2)(2x^2+z_3^2).
$$
For $x=c,d$ we have $z_3<x$, so $|Y|<3x^2$, impossible.
This proves the assertion using only hypothesis 2.

There is a stronger numerical form. Put $n=x/G$. By (2),
$8J^2-9=m n^2$ for some positive integer $m$. We have
$n^2\equiv1\bmod16$ since all its primes are $\pm1\bmod8$,
so $m\equiv15\bmod16$. The value 15 is impossible since
$3\mid 8J^2-9$ implies $9\mid 8J^2-9$ and $3\nmid n$.
The value 31 is impossible modulo 3. Thus
$$
              47x^6/G^2\le |N|<8(x^2+2d^2)(2x^2+d^2).         \tag{5}
$$

Now let $P=G_i G_j$ for any two lines. In §3 the orders of
$v_i/v_j$ show that $PA_0,PB_0$ are integers, and the same
trace calculation at every $p\mid G_t$ gives
$G_t^2\mid PA_0$ or $G_t^2\mid PB_0$ since both other lines
are primitive there. Thus $G^2\le P^3(1+2h^2)$.

Suppose $P\le7$. For $h\le3$, (5) gives $47n^2<1672$, so $n=1$.
Also $G_t^2\le7\cdot19=133$, leaving only 1 or 7 for $G_t$.
By coprimality $x=P G_t\le7$, contrary to (1) for a nonleast
corner. For $h\ge3$ the right hand side of (5) is below $21d^4$
and $1+2h^2\le19h^2/9$. This gives
$$
 x^8<\frac{21\cdot343\cdot19}{47\cdot9}d^6<19^2d^6,
$$
again contradicting (1) for any nonleast corner.

## 5. Further conditions at the least root

For any corner take the positive endpoint signs. Then
$\bar v_j^2=x^4/v_j^2\in(0,x^2)$, so
$-x^2<\bar H<2x^2$, giving
$x^2/(2\sqrt2)<Y<\sqrt2 x^2$ and $|N|<8x^4$.
By (2) the product of $p^{6k-2g}$ over all primes at which the
positive ratios coincide is less than $8x^4$. In particular the part
of $x$ where all three lines are primitive and aligned is below
$\sqrt2\,x^{2/3}$.

Suppose $x=a=p^k$. By the prime corner theorem one line has
$G_t=p^g$ with $0<g<k$, and both others are primitive.
The three positive ratios cannot all agree, since that would give
$p^{2(k-g)}<8$. Let $o$ be the unique line whose ratio differs.
Reversing its sign gives $Y'=Y-2s_o z_o y_o$ with
$p^{6k-2g}\mid9x^4-8(Y')^2$. The latter nonzero integer is
negative because $p^{6k-2g}>9x^4$. Hence
$$
                 z_o y_o>\frac{(p^{k-g}-4)x^2}{4\sqrt2}.
$$
For the original positive signs, $v_p(N)=4g$ if $o=t$ and zero
otherwise. In the first case the three summands of $H$ at one
place have orders $4k,4k,2g$, and the trace gives order $2g$ at
the other as well. In the second case each place has exactly one
summand of order zero.

One can also use a pair of ratios alone. Write $z_1=c,z_2=b,z_3=d$,
$\beta=v_1/v_3$, and
$$
 D=(d-c)^2-2(y_3-y_1)^2=x^2(1-\beta)^2/\beta.
$$
If the lines to $c,d$ have the same positive ratio at a prime
$p\mid x$ (or either has $g_j=k$), then
$p^{2k-\max(g_1,g_3)}\mid D$ by taking the norm of $v_3-v_1$.
These divisibilities multiply, and $4\mid D$. Put $T=x/\sqrt{Q}$
where $Q$ is the product of those odd prime powers. As
$1/\sqrt2<c/d<\beta<1$,
$$
  2\sqrt\beta/T\le1-\beta<\frac{b^2-x^2}{(1+c/d)d^2},\qquad
  T>\frac{2\cdot2^{-1/4}}{1-2^{-1/2}}.
$$
For a prime-power $x$ with this agreement one must have
$t\in\{1,3\}$ and $p^g=T^2>16+12\sqrt2$.

If $o=t$, the primitive pair has equal positive ratios at $p$.
Its larger Pell element divided by its smaller is a unit
$\alpha>1$ as in §3. By the same trace divisibility
$\alpha>A_0\ge p^{2g}$. The ratio of the corresponding endpoint
roots is still larger, since $(z+\sqrt{x^2+z^2})/z$ decreases in $z$.
Hence $d/b>p^{2g}$. The displayed estimate with $T\le x$
gives $x>(d/b)^2>p^{4g}$, so $k>4g$. None of these restrictions
excludes every prime power at the least corner.
