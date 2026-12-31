# Three independent square classes for two partial sides

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Keep [the seven-root setting](README.md) with
$x=p^kq^\ell$, $A=p^g$ and $B=q^h$ the two strictly partial
side gcds. Use the [two-change orientation](two-changes-range.md#1-coordinates)
with positive $w_i$ and put
$$
 X=w_1/w_2=(a+b\sqrt2)/D,\qquad D=AB,\qquad
 t=X+X^{-1}=2a/D,\qquad C=1+X^2 .
$$
Here $D<a<3D$, $a^2-2b^2=D^2$ and $(a,D)=1$. Indeed the
two absolute orders of $X$ at the underlying primes are $g,h$,
so $D$ is the least denominator. The real bounds follow from
$2<t<6$ as in [the product argument](two-change-product.md#1-a-local-unit-relation).

**Theorem.** With just seven roots, neither $a$ nor $D^2+8a^2$
is a square. The three elements
$$
                 1+X^2,\qquad 1+2X^2,\qquad 2+X^2              \tag{1}
$$
are independent modulo squares in $K=\mathbf Q(\sqrt2)$.
The field obtained by adjoining their square roots has degree
eight over $K$.

Both arguments are elementary. The only size estimate needed is
$$
                 x/D=p^{k-g}q^{\ell-h}\ge7\cdot17>32,           \tag{2}
$$
since $p,q$ are distinct split odd primes. No slope bounds or
computer-assisted exclusions are used. The classes determine
the points over zero and infinity on a fixed-ratio curve in §3.

## 1. A norm on the two branches

Use $u=1/(w_1w_3)$, $v=w_2/w_3$ and $s=Xuv=w_3^{-2}$.
The corner equation and the two places give
$$
 \begin{gathered}
              C(u^2+v^2)=1+6s+s^2,\\
 \begin{array}{c|rrrr}
         &X&u&v&s\\\hline
  p&g&2k-g&0&2k\\
  q&h&0&2\ell-h&2\ell .
 \end{array}
 \end{gathered}                                                 \tag{3}
$$
Conjugation negates the orders of all four elements. Each is
a unit away from $pq$. At either real embedding $0<s<6$.

Suppose $C=\theta^2$ in $K$. At the two selected places,
$\theta v$ at $p$ and $\theta u$ at $q$ reduce to signs.
Choose $\delta=\pm1$ and the sign of $\theta$ so that
$T=\theta(v+\delta u)$ reduces to one at both. Then
$$
 T^2=1+2(3+\delta t)s+s^2,\qquad
 \bar T=\chi T/s,\qquad \chi=\pm1 ,
$$
since $\bar\theta=\pm\theta/X$. Put $F=T-1-\chi s$.
It is nonzero, as otherwise $3+\delta t=\chi$, forcing
$t=2$ or 4 in our positive range. The first is excluded by
distinctness and the second requires $\sqrt3\in K$.

Factoring $T^2-(1+\chi s)^2$ shows that $F$ has order at
least $2k-g$ at $p$ and $2\ell-h$ at $q$. The other factor
reduces to two at both places. Since $\bar F=\chi F/s$ and
$F$ is integral away from $pq$, we obtain
$$
                        x^2/D^2\le|F\bar F|<32^2 .
$$
For the upper bound use $|T|^2\le1+18s+s^2$. This contradicts (2).

The element $DX$ is a square in $K$. Its ideal is a square
by (3), and $\mathbf Z[\sqrt2]$ is principal. The remaining
unit is totally positive, hence a power of $3+2\sqrt2$ and
itself a square. As $C=2aX/D$, the class of $C$ is that of
$a$, proving the first assertion.

## 2. The same descent as on the diagonal

Suppose $M^2=D^2+8a^2=9D^2+16b^2$. Put
$$
          L=32b^2/D^2,\qquad R=L+18,\qquad Y=32abM/D^3 .
$$
Then $R>18$ and
$$
              Y^2=L(L+16)(L+18)=R(R-2)(R-18).
$$
This is exactly the curve $E'$ in the
[diagonal two-isogeny descent](../diagonal-series/square-classes.md#2-the-two-isogeny-descent).
For clarity, $r=(R-2)(R-18)/(4R)>0$ satisfies
$$
           r(r+2)(r+8)=\left(\frac{Y(R^2-36)}{8R^2}\right)^2 ,
$$
since $r+2=(R-6)^2/(4R)$ and $r+8=(R+6)^2/(4R)$.
That descent rules out every positive rational coordinate $r$.

The two odd integers $a,D^2+8a^2$ are coprime. Their nonsquare
classes are independent over $K$, since a positive rational
square in $K$ is a rational square or twice one. The product
of the last two elements of (1) is $X^2(1+2t^2)$, of class
$D^2+8a^2$. Conjugation interchanges their classes, so neither
one can lie in the span of the fixed class of $a$ without
their product being a square. This proves independence.


## 3. The curve at fixed $X$

If the remaining midpoints exist, put $2r_i^2=z_i^2+z_3^2$
for $i=1,2$. Let $W=w_2$, so $w_1=XW$. The equations for
$2WZ_3/x$, $2\sqrt2\,Wy_3/x$, $2\sqrt2\,Wr_1/x$ and
$2\sqrt2\,Wr_2/x$, where $Z_3$ is the signed endpoint, have
respective squares
$$
 \begin{aligned}
 f_1(W)&=CW^4-8W^2+1+X^{-2},\\
 f_2(W)&=CW^4-4W^2+1+X^{-2},\\
 f_3(W)&=(1+2X^2)W^4-10W^2+1+2X^{-2},\\
 f_4(W)&=(2+X^2)W^4-10W^2+2+X^{-2}.
 \end{aligned}                                                  \tag{4}
$$
These follow by substituting $2Z_i/x=w_i-w_i^{-1}$.
The smooth projective model over $K$ obtained by adjoining
all four square roots has genus **49**.

In fact the four quartics have sixteen distinct geometric roots.
As quadratics in $W^2$ their discriminants are
$64-4t^2,16-4t^2,96-8t^2,96-8t^2$, all nonzero because
$t$ is rational, $2<t<6$ and $t\ne4$. None has a zero at zero.
For disjointness put
$u_i=(w_i-w_i^{-1})^2/4$ for $i=1,2$ and $u_3=u_1+u_2-1$,
now with $w_1=XW,w_2=W$ as functions of $W$.

* The first two equations cannot vanish together. If the first
  and one of the last two vanish, the two side values $u_i$
  are $0,1$ in some order. This gives one $w_i=\pm1$ and
  the other of the form $\pm1\pm\sqrt2$, so their ratio has
  norm $-1$ instead of one.
* If the second and one of the last two vanish, the side values
  are $1,-1$. One $w_i$ is real and the other is $\pm\sqrt{-1}$,
  contradicting real $X$.
* If the last two vanish, then $u_1=u_2=1/3$, giving
  $w_i^2\in\{3,1/3\}$. The positive ratio $X$ would be
  $1,3$ or $1/3$, all impossible.

The disjoint simple zeros give a degree-sixteen cover,
ramified with index two at each of the sixteen roots and
unramified at infinity. Thus $2g-2=-32+16\cdot8=96$.

Both over $W=0$ and over $W=\infty$ there are precisely **two
Galois orbits of size eight**. At infinity divide the four
square roots by $W^2$ and use their leading coefficients.
The first two radicands coincide and the three distinct classes
are independent by (1). The same argument at zero uses the
conjugate coefficients. In either fiber the sign of the ratio
of the first two square roots distinguishes the orbits.

There is a concrete limitation on how these fibers can be used.
That ratio on a septuple with the two extra midpoints equals
$$
                 \frac{w_3^2-1}{w_3^2+1}.
$$
At the chosen $p$-place $W$ has a pole and this ratio reduces
to $+1$. At the conjugate $q$-place $W$ also has a pole but
the ratio reduces to $-1$. The other two places give the two
signs at a zero of $W$. Here we use the orders in the
[two-change table](two-changes-range.md#1-coordinates).
Thus there is no third orbit in either fiber left over after
allowing these local branches. This observation alone does
not exclude the remaining two-change case.
