# A five-eighths bound for seven roots

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $N(Y)$ count primitive septuples of positive integers with
$x\le Y$ and
$$
 2y_i^2=x^2+z_i^2\quad(1\le i\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x ,
$$
where $x,z_1,z_2,z_3$ are pairwise distinct. The other two
midpoints are unrestricted. There are no conditions on prime
multiplicities, progression gcds or signs.

**Theorem.** For $Y\ge3$,
$$
       \boxed{N(Y)\le Y^{5/8}\mathcal B(Y)},\qquad
       \mathcal B(Y)=
         \exp\!\left(O\left(\frac{\log Y}{\log\log(3Y)}\right)\right).
$$
In particular $N(Y)\ll_\epsilon Y^{5/8+\epsilon}$. If every prime
$p\parallel x$ shares a line with some $z_i$, the exponent drops
to $1/2$. Each primitive full grid gives such a septuple from
either large coefficient corner $x=c,d$, up to bounded multiplicity,
so the first bound also counts grids with $c\le Y$.
For full grids [a separate argument](three-fifths.md)
gives the stronger exponent $3/5$.
The [arbitrary-order extension](least.md) keeps $5/8$
even with $x$ the smallest of the four roots.

The key is to keep a congruence for the primes appearing in
a signed triple product, while the omitted primes contribute
a fourth power in an imaginary quadratic ring. We do not need
a uniform bound for points on the [genus-two curve](triple.md),
or a finiteness theorem for full grids. A [symmetric version](product-fibers.md)
combines all three pairs and counts by the denominator of the
signed product, including arbitrary prime powers in the congruences.

## 1. Choosing the product

Use the [factorization by multiplicities](determinant.md#1-the-supports-of-two-quotients)
$$
     x=RX,\qquad R=\prod_{p^d\parallel x,\ d\ge2}p^d,\qquad
     A=\operatorname{rad}(R),\qquad X=PF,\qquad F=H_1H_2H_3 .
$$
Here $P$ is the product of the primes occurring just once in $x$
and in none of the $z_i$. The remaining primes occurring once
are grouped by the unique $z_i$ they divide, giving $H_i$.
We will prove, in dyadic ranges as in the
[congruence estimate](determinant.md#3-combining-the-projections),
that the number $n$ of septuples satisfies
$$
                  n\le\mathcal B(Y)\,A P\sqrt F .               \tag{1}
$$
All parameters on the right can be those of any member of
the range, at the cost of an absolute factor. In the proof we
also group by the finitely many choices of indices, signs and
cases, and by dyadic intervals for the extra products below.
A fixed power of $\log(2Y)$ is absorbed by $\mathcal B(Y)$.

Write $w_i=(\pm z_i+\sqrt2 y_i)/x$. If $H_3>\sqrt F$, all orders
of $w_3$ are supported above $A P F/H_3$. The
[small-radical estimate](universal.md#1-counting-with-a-small-radical)
proves (1) at once. Suppose henceforth $H_3\le\sqrt F$.

For independent endpoint signs put
$$
                  h=w_1w_2w_3,\quad S=w_1w_2,\quad V=w_1/w_2 .
$$
Let $N$ be the product of the primes of $F$ at which $h$ has
nonzero order. For each such prime the three local orders of
the $w_i$ are $0,\pm1,\pm1$ in some order. Across the four
orientations up to simultaneous inversion, each prime of $F$
occurs in $N$ twice. We can therefore choose signs with
$$
                        N\le\sqrt F .
$$
Write $K$ for the product of the primes of $H_3$ **omitted**
from $N$, so $K\le\sqrt F$ too.

In lowest terms write
$$
       S=(a+b\sqrt2)/D,\qquad a^2-2b^2=D^2,\qquad D>0 .
$$
We have $a>0$ and $(a,D)=(b,D)=1$, since $D\mid x^2$ is odd
and the coordinates are reduced. At every prime of $N$, $h$ has
absolute order two and $w_3$ has absolute order at most one.
Thus
$$
                             N\mid D .                          \tag{2}
$$

## 2. Fixing all but a fourth power

Fix $A,P,N$ as integers. There are at most $\mathcal B(Y)$
possibilities for $h$. Its denominator $L$ divides $x^3$,
with primes only in $A P N$. The elementary exponent count in
[the radical argument](universal.md#1-counting-with-a-small-radical)
still works for $Y^3$ in place of $Y^2$. Orders in the two places
over a prime are opposite, and the real bounds give only boundedly
many unit translates per choice of orders. By the
[nonunit argument](../progression-extension/three-whole.md#2-the-product-of-the-three-elements-is-never-a-unit)
$$
       E=L^2(6-h^2-h^{-2})\in\mathbf Z,\qquad 0<|E|<192Y^6 .
$$

We claim that
$$
                a=fK^2,\qquad f\in\mathbf Z_{>0},              \tag{3}
$$
with at most $\mathcal B(Y)$ possibilities for $f$ once
$A,P,N,h$ are fixed, even as $K$ varies. At a prime dividing $K$
the orders of $w_1,w_2$ are opposite and $w_3$ is a unit.
Thus $S$ is a unit, $V$ has absolute order two, and
$$
                (S+S^{-1})(V+V^{-1})=6+w_3^2+w_3^{-2}
$$
gives $K^2\mid a$. The
[coordinate identity](separate.md#2-one-coordinate-divides-the-fixed-integer)
is
$$
        E=L^2(S+S^{-1})(V+V^{-1}-h^2/S-S/h^2).                 \tag{4}
$$
At a prime of $K$ the bracket has order at least $-2$, so any
excess order of $a$ over two is accounted for by $E$. Away from
$x$ the bracket is integral and $S+S^{-1}=2a/D$, so each such
prime power in $a$ divides $E$. All primes of $F$ outside $K$
divide $D$. This follows from (2) on $N$, and elsewhere the
shared line is 1 or 2, giving $S$ absolute order one.
Thus the part of $f$ away from $AP$ divides $E$. The divisor
bound for $E$ and the exponent count on $AP$ give the claim,
since $a\ll D\le Y^2$.

Now use $\mathbf Z[\sqrt{-2}]$, which is norm Euclidean by
rounding both coordinates. We have
$$
                N_{\mathbf Q(\sqrt{-2})/\mathbf Q}
                    (D+b\sqrt{-2})=a^2=f^2K^4 .
$$
The two conjugates are coprime since $D$ is odd and $(D,b)=1$.
At each prime of $K$ exactly one factor above it therefore
occurs, with multiplicity at least four. Consequently
$$
                  D+b\sqrt{-2}=\alpha\beta^4,\qquad
                  N(\alpha)=f^2,\quad N(\beta)=K,               \tag{5}
$$
where $N(\cdot)$ in (5) denotes the field norm. There are
$\mathcal B(Y)$ choices of $\alpha$ by factoring $f^2$ in this
ring with two units. Since $N\mid D$, the norm $f^2$ is prime
to $N$.

## 3. Directions forced by the retained primes

Write $\beta=m+n_0\sqrt{-2}$. This pair of integers is primitive
since its norm $K$ is squarefree, and both absolute coordinates
are at most $\sqrt K$. By (2) and (5) we have
$$
 \operatorname{Tr}\!\big(\alpha(m+n_0\sqrt{-2})^4\big)
                                  \equiv0\pmod N.               \tag{6}
$$
For each odd prime of $N$ this is a nonzero binary quartic modulo
that prime. Over an algebraic closure the two conjugate linear
forms are independent, and both coefficients are nonzero because
$\alpha$ has unit norm there. Thus at most four projective
directions occur per prime.

There are at most $4^{\omega(N)}\le\mathcal B(Y)$ choices of
these directions together. For each choice, two distinct rational
directions have nonzero determinant divisible by $N$. For $K$
in a dyadic interval with lower endpoint $K_0$, the same
[spacing argument](determinant.md#2-recovering-a-condition-at-the-omitted-primes)
as for the pair quotients gives $O(1+K_0/N)$ directions. Indeed
on the chart $|m|\ge|n_0|$ the slopes in $[-1,1]$ are separated
by at least $N/(2K_0)$, and the reciprocal chart covers the rest.
Primitivity leaves only a common sign, which drops out of (5).

Each choice recovers $D,b$, hence $a>0$ and $S$. Then $w_3=h/S$
and the corner equation gives $V+V^{-1}$ since $S+S^{-1}>0$.
There are at most two choices for $V$, and positivity recovers
$w_1,w_2$. Primitivity fixes the scale from the ratios as in
[the seven-root reconstruction](universal.md#1-counting-with-a-small-radical).
Summing over $A,P,N$ in their dyadic intervals costs at most
$$
      \mathcal B(Y)\, A P N(1+K/N)
                \le \mathcal B(Y)\, A P \sqrt F .
$$
This proves (1).

## 4. Combining the counts

The [pair congruences](determinant.md#4-a-gain-from-the-free-primes)
give
$$
       n\le\mathcal B(Y)\,A\left(X^{3/5}+X^{2/3}P^{-1/6}\right).
$$
When $P\ge X^{1/4}$ this is at most $\mathcal B(Y)A X^{5/8}$.
When $P\le X^{1/4}$ use (1), since $P\sqrt F=\sqrt{PX}$.
Thus every group has at most
$$
            \mathcal B(Y)\,A X^{5/8}
             \le\mathcal B(Y)\,Y^{5/8}R^{-1/8}
$$
members by $A\le\sqrt R$. Summing proves the theorem. For $P=1$
the same argument using (1) alone gives the exponent $1/2$.
