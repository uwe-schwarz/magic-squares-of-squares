# A large corner sharing two of its three prime powers

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
In a primitive magic square of nine distinct positive integer squares
let $x=c$ or $d$ be one of the two largest
[coefficient corners](../progression-extension/). Write $z_1,z_2$
for its neighbors and $z_3$ for its opposite, with $G_i=(x,z_i)$.
Suppose
$$
       x=PQR,\qquad G_1G_2G_3=PQ ,
$$
where $P,Q,R$ are positive powers of three distinct primes. In
particular, when $x$ is squarefree exactly two of its primes are
shared. There is no height or exponent cutoff.

**Theorem.** The two shared powers cannot be on the same side.
With the signs aligned at the unshared power $R$ as in §1, the
only remaining patterns are the following. An entry describes the
relative orders of the two locally primitive lines at that power.

| Location | At $P$ | At $Q$ |
| --- | --- | --- |
| Different sides | opposite | opposite |
| Side $P$ and diagonal $Q$ | either | opposite |
| Both on the diagonal, after a possible exchange | equal | opposite |

Thus no side shares two primes at a squarefree $x=pqr$, since
[full sharing](../progression-extension/four-whole.md) is already
impossible. The cases in the table are necessary conditions.

The [quartic test at 41](forty-one.md) further restricts all three
rows. The [genus-three argument](count.md) bounds the number of
grids with $x\le Y$ by $O_\epsilon(Y^{1/5+\epsilon})$ in the first
two rows and $O_\epsilon(Y^{1/4+\epsilon})$ in the last. The
[fixed-denominator argument](ratios.md) and
[an elementary coordinate divisibility](separate.md) allow both
powers to vary even with an arbitrary cofactor. The
[projective larger sieve](all-three.md) gives a bound of
$O_\epsilon(Y^{1/3+\epsilon})$ across **all** three-prime
cases, allowing arbitrary partial sharing. For $s\ge4$ distinct
primes one has [the exponent $1-2/s$](universal.md#3-a-fixed-number-of-primes-in-a-full-grid)
in place of $1/3$. With no restrictions on prime divisors
[the exponent $5/8$](five-eighths.md) holds even for the
seven incident roots alone. For full grids, [the two pairs of
opposite sides](three-fifths.md) improve the exponent to $3/5$.
The [surface estimate](../surface-approach/salberger.md)
lowers it to $3/8$.
Counting instead by the [least root](least.md) gives $5/8$
for seven roots and [a separate argument](../surface-approach/least.md)
gives $3/5$ for full grids. When the [signed triple product](triple.md)
has prescribed denominator $L$, the [three pair products](product-fibers.md)
give at most $\mathcal B(Y)(1+Y^{1/3}/L^{7/9})$ septuples,
where $\mathcal B(Y)=\exp(O(\log Y/\log\log(3Y)))$.

There are also height bounds with an **arbitrary cofactor**.
For $x=Mp^kq^\ell$, with $p,q$ distinct and prime to $M$,
suppose $p$ is strictly partially shared. If $q$ is shared in
full, then [the two orientations](full-height.md) give
$x<2^{43}M^{24}$. If $q$ is free, [the approximation argument](free-height.md)
gives $\log x<(2M)^{2\cdot10^9}$. For any number of primes,
[alignment of the three orders](full-short.md) gives additional
height and counting bounds.

**If $7\parallel x$ and there is no partial sharing**, at least
two primes must be shared by [the exclusion at seven](../three-squarefree-one/).
Three are impossible. Name $P=7$ and let $Q$ be the other shared
power. The prime 7 must be on a side since a diagonal gcd sees
$-1$ as a square. If $Q$ were also on a side, (1) below and
[the tenth-power bound](../progression-extension/four-whole.md#1-a-power-on-a-side)
would give
$$
 Q^5<\sqrt{12}\,x,\qquad x=7QR<8(7Q)^3,\qquad
                     Q^2<8\sqrt{12}\cdot7^3<10000 .
$$
Then $x<8\cdot700^3<10^{10}$ contradicts even the
[seven-root lower bound for the least root](../progression-descent/least-scan.md).
Thus **$Q$ is on the diagonal**, where the two primitive lines
have opposite orders. This includes every squarefree $x=7qr$.

## 1. The free power and the signs

Write $2y_i^2=x^2+z_i^2$, with $z_1^2+z_2^2=x^2+z_3^2$.
Choose signs in $K=\mathbf Q(\sqrt2)$ so that the three elements
$$
            w_i=(Z_i+\sqrt2\,y_i)/x,\qquad Z_i=\pm z_i
$$
have positive orders at the same place over the prime of $R$.
As in the [whole-power calculation](../progression-extension/three-whole.md#1-orienting-the-three-lines),
each $w_i$ is positive of norm $-1$, and changing $Z_i$ inverts
it. At a shared power, the corresponding line has order zero and
the remaining two orders are each the exponent of the power up to
sign. They are either equal or opposite, independently of the choice
of place. Each prime is $\pm1\bmod8$ and at least seven. A shared
diagonal prime is $1\bmod8$, hence at least 17.

At least one of $P,Q$ has opposite orders by the
[alignment obstruction](../progression-extension/README.md#4-how-much-alignment-is-possible).
Let $M$ be the product of those with opposite orders. Then
$$
                              R<8M^2 .                           \tag{1}
$$
Indeed the [signed sum](../progression-extension/partial-side.md#1-the-two-factors)
$$
       L=(xw_1)^2+(xw_2)^2-(xw_3)^2=3x^2+2\sqrt2\,Y
$$
has $Y$ integral with $|Y|<3x^2$. At $R$ it has order at least
four times the exponent on the chosen side and twice the exponent
on the other by the trace. At each shared power with equal orders
the corresponding lower bounds are both twice the exponent, by
using the place where the nonzero orders are positive and then
taking the trace. Hence
$$
  L/(x/M)^2=3M^2+2\sqrt2\,Y_0,\qquad Y_0\in\mathbf Z,\quad
                         |Y_0|<3M^2 .
$$
Its norm is nonzero and divisible by $R^2$, giving
$R^2\le |9M^4-8Y_0^2|<63M^4$.

## 2. A unique opposite pair must be on the diagonal

Suppose that the orders are equal at $P$ and opposite at $Q$.
If $Q$ lies on a side, the
[tenth-power bound](../progression-extension/four-whole.md#1-a-power-on-a-side)
and (1) give
$$
                 Q^5<\sqrt{12}\,PQR,\qquad Q^2<8\sqrt{12}\,P .
                                                                    \tag{2}
$$
Let $i,j$ be the two primitive lines at $P$. Their quotient
$w_i/w_j$ has denominator $D=Q^2$ if the powers are on the
same line, and $D=Q$ otherwise. Indeed the orders cancel at $P,R$
and at $Q$ the two orders are opposite or one is zero.

The [one-power argument](../progression-extension/three-whole.md#3-a-bound-for-one-prime-power-on-a-line)
gives
$$
          P^4<3D\quad(P\text{ on a side}),\qquad
          P^2<5D\quad(P\text{ on the diagonal}).
$$
Only the denominator calculation has changed from that argument.
Explicitly, $(w_iw_j)\pm(w_iw_j)^{-1}$ has order minus twice
the exponent at $P$, so the corresponding signed difference or
sum of $w_i/w_j$ and its inverse has order at least twice that
exponent. For a side the irrational coordinate of $Dw_i/w_j$
is twice a product of coprime integers below $\sqrt{3D}$, and
one is divisible by $P^2$. On the diagonal the rational coordinate
is divisible by $P^2$ and below $5D$.

For a side, (2) would give $P^3<24\sqrt{12}$, impossible.
For a diagonal, $D=Q$ since $Q$ is on a side, so (2) gives
$P^3<200\sqrt{12}$, impossible since $P\ge17$. This proves
the claim.

## 3. Opposite orders twice on one line

Suppose $P,Q$ both lie on line $t$ and the orders on the two
remaining lines $i,j$ are opposite at both powers. Put $G=PQ$.
Then
$$
                  w_i w_j/w_t^2=\lambda^{2m},\qquad
                         \lambda=1+\sqrt2 ,
$$
since all finite orders cancel, and the unit is totally positive.
Inverting all three together if necessary, the
[unit reduction](../progression-extension/two-primes.md#2-four-primitive-coordinates)
applies with its $J=R$ and $m=0,1,2$. The coprimalities there
still hold. In fact $Rw_t$ has coprime coordinates, and
$G w_i/(\lambda^m w_t)$ has orders zero and twice the exponent
in some order at each prime of $G$. Its two coordinates are
therefore coprime and both are units at every prime of $G$.

The [diagonal proof](../progression-extension/two-primes.md#4-the-exceptional-line-is-the-diagonal)
and the [side proofs for $m=0,1$](../progression-extension/two-primes.md#3-the-exceptional-line-is-a-side)
use only these coprimalities and the size bounds on the roots.
They exclude all these cases. It remains to handle a side with
$m=2$, where the cited proof uses that $G$ is a prime power.

Write $Rw_t=a+b\sqrt2$, $C=3a+4b$, $H=2a+3b$. In this case
the same side calculation gives positive coprime $C,H$ with
$$
 R^2=2H^2-C^2,\qquad 1/2<C/H<2,\qquad
                   4CHAB=G^2(b^2-a^2)
$$
for $A+B\sqrt2=G w_i/(\lambda^2w_t)$, after naming $i$ the other
side. In particular $G^2\mid CH$. The factors $C,H$ are odd,
and reducing them at $b-a,b+a$ gives
$$
            (C,b^2-a^2)\mid7,\qquad (H,b^2-a^2)\mid5 .
$$
If $G^2$ divides a single coordinate, the other is at most seven,
forcing both below 15. Otherwise $P^2,Q^2$ divide different
coordinates. In that case, writing $T=\max(P,Q)$, $S=\min(P,Q)$,
the part of $H$ left after dividing out its assigned square
divides $b^2-a^2$, so $H\le5T^2$. It follows that
$$
      R<5\sqrt2\,T^2,\qquad
      T^5<\sqrt{12}\,STR,\qquad T^2<5\sqrt{24}\,S .
$$
Thus $T<25$. The only possible powers below 25 are $7,17,23$.
For $T=17$ we have $S\le7$, and for $T=23$ we have $S\le17$,
contradicting the last inequality in both instances. This proves
the theorem.
