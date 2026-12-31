# Two partial sides with only seven roots

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Consider **seven distinct positive integers**
$x,z_1,z_2,z_3,y_1,y_2,y_3$ satisfying
$$
   x^2+z_i^2=2y_i^2\quad(i=1,2,3),\qquad
   z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
Suppose
$$
 \begin{gathered}
   x=p^kq^\ell,\qquad A=\gcd(x,z_1)=p^g,\qquad
   B=\gcd(x,z_2)=q^h,\\
   p\ne q\text{ primes},\qquad 0<g<k,\quad 0<h<\ell,\qquad
   r=k/g,\quad s=\ell/h .
 \end{gathered}
$$

**Main result.** There are [only finitely many such septuples](finiteness.md)
even with both ratios unrestricted. The [Runge argument](runge.md)
and [explicit estimate](height.md) give $\log\log x<10^{10}$
with natural logarithms. Christian's [seven-root estimate](seven-bound.md),
[two-place bound](direct-height.md) and
[weighted argument](weighted-height.md) give $x<10^{10^{29}}$.
When exactly one of the powers is
shared in full, [no such septuple exists](../full-side-pair/).

The [one-change exclusion](one-change.md) leaves only one sign
pattern for two partial powers. The two sides must agree with
one another and disagree with the diagonal in the sense of §1.
This computer-assisted argument uses only the seven roots above.
In the remaining orientation the three
[leading square classes](leading-classes.md) are independent
by a norm and a two-isogeny descent. This step needs no slope
bounds. With the additional midpoints the corresponding
fixed-ratio curve has genus 49.

For the remaining two-change pattern the
[combined interval bound](two-change-interval.md) and the
[strip through 83](eighty-strip.md) give
$$
      2^{31}<AB<2^{78},\qquad 83<\min(2r-1,2s-1)<825 .
$$
Indeed the interval bound first gives a minimum above 73.
A minimum at most 83 would then force $AB<2^{31}$ by the
last strip, contradicting the strict lower bound on $AB$.
The [height calculation](two-change-interval.md#4-bounding-the-larger-slope-and-the-corner-root)
also gives $\max(2r-1,2s-1)<4100$ and $x<10^{6800}$.
This uses [local polynomials](two-changes-range.md),
[reversed evaluations](reversed-jets.md) with
[alternation of Taylor pairs](alternating-steps.md), and a finite
extension of the [product lower bound](two-change-product.md).

This page proves the first step for two partial powers.
The [discriminant argument](unbounded.md) controls the cases in
which both ratios grow. The final step uses two gaps in a single
series and a nonvanishing argument at 2.

**First step.** For each fixed real $R$ there are only finitely
many such septuples with
$$
                          \min(r,s)\le R .
$$
Equivalently, along any sequence of increasing height in this
case **both** $g/k$ and $h/\ell$ tend to zero. The primes and
all four exponents may vary. The theorem includes the two-change
and one-change sign patterns. The proof uses Faltings's theorem
and Siegel's theorem and gives no numerical height cutoff.
In the remaining regime a hypothetical infinite family would have
the larger of $r,s$ divided by the smaller tending to two.
No calculation of a lattice or residue certificate enters this proof.

The hypotheses apply at either of the two largest coefficient
corners of a primitive magic square of nine distinct positive
squares with these side gcds. Take $z_1,z_2$ at the neighbors,
$z_3$ opposite, and $y_i$ at the three midpoints from $x$.
The other two midpoint equations play no role. In particular
the theorem does not rely on a finiteness result for all nine
squares.

The starting point is the
[two-variable construction of Christian (keeperxy)](https://github.com/keeperxy/magic-squares-of-squares/blob/bbe65030dbc6a426c7478107b20469844f39364d/research/progression-extension/two-sides.md).
We change variables to obtain two units supported over separate
primes. Weighted order estimates put a hypothetical infinite
family on a fixed curve. On the curve
the separate prime supports force disjoint divisors. Ramification
and a logarithmic derivative then rule out the low genera.

## 1. Separating the two supports

The two coprime side gcds force primitivity. If $x$ were even,
all the $z_i$ would be even, so $x$ is odd and then all seven
roots are odd. At $p$ the first neighbor has order $g$ and
the second is a unit. By the corner identity the third is
also a unit. The midpoint equations show that the $y_i$ have
the same orders as the corresponding $z_i$ at $p$. The
analogous assertions hold at $q$. Dividing a primitive midpoint
equation modulo either prime shows that two is a quadratic
residue. Thus both primes split in $K=\mathbf Q(\sqrt2)$
and both are at least seven. Also $z_i<\sqrt2\,x$ for every
$i$ by $z_3<x$.

Write $\rho=2r-1$ and $\sigma=2s-1$. At present we only need
$\rho,\sigma>1$. The [last section](#7-a-lower-bound-for-the-limiting-ratios)
gives the slightly stronger bounds needed at the limiting step.

For suitable signs let
$$
    w_i=(\pm z_i+\sqrt2\,y_i)/x,\qquad
    X=w_1/w_2,\qquad u=1/(w_1w_3),\qquad v=w_2/w_3 .
$$
The $w_i$ are positive of norm $-1$, and changing an endpoint
sign inverts the corresponding element. In particular $X,u,v$
are positive of norm one. They and their inverses are bounded
at both real places, since $z_i<\sqrt2\,x$.

After exchanging the sides and primes if necessary, there are
places over $p,q$ with the following orders.
$$
 \begin{array}{c|ccc}
     & X&u&v\\ \hline
   p & m&n&0\\
   q & h&0&j
 \end{array}
 \qquad j=2\ell-h .
 \tag{1}
$$
The other places over these primes have negated orders and
there is no other finite support. Put
$$
       A_0=p^m,\qquad \alpha=n/m,\qquad \beta=j/h=\sigma .
$$
Say two lines agree when they have equal values of
$\operatorname{sgn}(\operatorname{ord}_{\mathfrak p}(w_i)
\operatorname{ord}_{\mathfrak q}(w_i))$. This is independent of
the endpoint signs and of which places over $p,q$ we choose.
The two cases use the following orientations.

1. **Two changes.** Choose $A\ge B$. Take the orders of the
   three $w_i$ to be $(-k+g,-k,-k)$ and
   $(\ell,\ell-h,-\ell)$.
   Thus $(m,n)=(g,2k-g)$ and $\alpha=\rho$.
2. **One change.** Label the sides so that lines 1 and 3
   agree at both primes. By the
   [signed norm](../side-agreement/), $A>2B^4/5$ and
   $s-1>7(r-1)/4$. Take the orders
   $(k-g,-k,-k)$ and $(\ell,\ell-h,-\ell)$.
   Thus $(m,n)=(2k-g,g)$ and $\alpha=1/\rho$.

The all-agreement pattern is excluded by the same signed norm
argument, which uses only the seven roots and the local facts
above. In both cases $A_0\ge B$. For the orders, factor
$(\pm z_i+\sqrt2\,y_i)(\pm z_i-\sqrt2\,y_i)=-x^2$ before
dividing by $x$. At $p$ the smaller of the two orders of the
factors on line 1 is $g$ since the two reduced coordinates
are units. The other order is $2k-g$. On the other lines the
smaller order is zero. The transposed statement holds at $q$.

Substitution in the corner identity gives
$$
       (1+X^2)(u^2+v^2)=1+6Xuv+X^2u^2v^2,\qquad
                        Xuv=w_3^{-2}.                          \tag{2}
$$
Indeed $w_2=v w_3,\ w_1=Xv w_3,\ w_1^{-1}=u w_3$ and
$w_2^{-1}=Xu w_3$. In particular, as a Laurent polynomial
in $X,u,v$ the equation (2) is irreducible over $K$.
Its quadratic in $v$ has discriminant specializing at $X=0$
to $4(1-u^2)$, a nonsquare. The linear coefficient $-6Xu$
is a unit in the Laurent ring in $X,u$, giving primitivity.

The following bound keeps track of a factor of $B$ that will
matter in comparing the two places.
$$
             B^{\beta-1}\ll A_0^{2+2\alpha}.                   \tag{3}
$$
In fact
$$
     J=(1+X^2)u^2-1
           =v\big(6Xu-v(1+X^2-X^2u^2)\big).
$$
At the two places over $q$ its orders are $j+h,-2h$ by
$\beta>1$ and $q\nmid6$. At the two over $p$ they are
$0,-2m-2n$. In particular it is nonzero. Its rational norm
is bounded at infinity and integral away from $p,q$, proving (3).
When $\alpha>1$ interchanging $u,v$ in the argument also gives
$A_0^{\alpha-1}\ll B^{2+2\beta}$.

Suppose the theorem false and take a sequence with $x\to\infty$
and $\min(r,s)\le R$. In the one-change case $r\le R$. In the
two-change case, if $s\le R$ the last transposed bound and
$A_0\ge B$ give a fixed upper bound on $\alpha$ as well.
Thus after passing to a subsequence
$$
          \alpha\longrightarrow \alpha_*>0,\qquad
          A_0\longrightarrow\infty,\qquad
          \beta\log B\le (3+2\alpha)\log A_0+O(1).              \tag{4}
$$
Here $\alpha_*$ is finite. The last inequality adds $\log B$
to (3) in logarithmic form. If $A_0$ were bounded, so would
be $B$, $\beta$ and $x$. We may take the sign pattern fixed.

## 2. Obtaining a fixed curve

At the chosen place over $p$, both $X$ and $u$ have positive
order. Equation (2) gives $v$ and $1/v$ as power series in
$X,u$ with constant term $1$ or $-1$. These series have
dyadic coefficients, since the successive equations divide
by signed twos. They converge to the actual values by the
unit derivative at odd primes. Likewise at the chosen place
over $q$ expand $u$ and $1/u$ in $X,v$. Fix both signs on a
subsequence.

The following construction uses Laurent polynomials $F$ in
$X,u,v$ over $K$, taken modulo (2). To impose orders at the
two places over $p$, expand both $F$ and $\bar F$ at the chosen
place. The second polynomial conjugates coefficients and negates
all exponents. The monomial $X^i u^l$ has order $m(i+\alpha l)$.
Similarly use both expansions at $q$, with weight $i+\beta l$
for $X^i v^l$. For the left side of (2) minus the right side,
write $E$. We have $\bar E=(Xuv)^{-2}E$. Since $E$ vanishes on
all these branches the linear conditions are well defined on
the quotient. Passing to rational coordinates doubles both
the dimension and the upper bounds on the number of equations,
including for the conjugated polynomials.

We use two cases after passing to a subsequence.

### Bounded second weight

Suppose $\beta\to\beta_*<\infty$. Choose a large integer $D$,
put $H=\lfloor D/\alpha_*\rfloor$ and $J=\lfloor D/\beta_*\rfloor$,
and take all monomials in the box of absolute exponent bounds
$D,H,J$ respectively. The dimension modulo (2) is exactly
$$
 \begin{aligned}
  &(2D+1)(2H+1)(2J+1)-(2D-1)(2H-1)(2J-1)\\
  &\qquad=8D^2(1/\alpha_*+1/\beta_*+1/(\alpha_*\beta_*))+O(D).
 \end{aligned}
$$
Indeed (2) has minimum and maximum powers zero and two in
each variable separately. These extrema add on multiplication,
so the subtracted box counts precisely the allowable multiples.

Require all coefficients of weight below $D/2$ to vanish in
all four expansions, using the limiting weights. At either
place over $p$ the indices start at $-D,-H$. Counting the
points of the triangle gives at most
$(5D/2)^2/(2\alpha_*)+O(D)$ conditions per place. At $q$
replace $\alpha_*$ by $\beta_*$. Thus the four together cost
at most
$$
              \tfrac{25}4 D^2(1/\alpha_*+1/\beta_*)+O(D),
$$
strictly less than the available dimension for large $D$.

Choose a nonzero class satisfying all conditions and clear
constant denominators. For sufficiently late points its orders
at the four places are at least $mD/3,mD/3,hD/3,hD/3$.
Indeed the indices of each expansion are bounded below and the
weights stay positive, so only finitely many indices could
threaten the relaxed bounds near their limiting values.
Every other finite place is integral. At both real places the
polynomial is bounded since it is fixed. A nonzero evaluation
would have absolute norm at least $(A_0 B)^{2D/3}$, which is
impossible for large $A_0$.

### Unbounded second weight

Suppose $\beta\to\infty$. Here $\log B=o(\log A_0)$ by (4).
Keep just monomials with powers zero or one in $v$, with
the same $D,H$ as above. They are independent by the quadratic
equation, giving $8D^2/\alpha_*+O(D)$ variables. Impose weight
$D/2$ at the two places over $p$ only. As above this costs at
most $(25/4)D^2/\alpha_*+O(D)$ conditions. Take a nonzero
solution with integral coefficients. The two orders over $p$
are eventually at least $mD/3$ again. At $q$ the two lower
bounds are $-hD$ and $-h(D+\beta)$, independently of $H$,
since $u$ is a unit there.

A nonzero value would therefore give
$$
    (2D/3)\log A_0\le (2D+\beta)\log B+O_F(1)
       \le(3+2\alpha+o(1))\log A_0.
$$
Choose $D$ large enough that $2D/3>3+2\alpha_*$.
This again forces $F$ to vanish at every sufficiently late point.

### The consequence of vanishing

In both cases $F$ is a nonzero function on the irreducible
surface (2). Its zero set on the torus has dimension at most
one. Adjoining $w_3$ by $Xuv=w_3^{-2}$ is a finite operation.
Hence after passing to a subsequence the points lie on one
fixed irreducible curve. They cannot form a finite set since
$A_0$ tends to infinity.

## 3. Lifting the two orders on a fixed curve

Pass to a subsequence with $B$ fixed or tending to infinity.
For each of $p,q$ we may assume that the oriented place is fixed
or that the underlying rational primes are pairwise distinct.

There is a nonzero polynomial relation between $X,u$, and another
between $X,v$. These can be taken over $K$ by multiplying conjugates.
At the chosen place over $p$ two distinct terms of the first
relation have equal minimum order. On a subsequence their
indices are fixed. The coefficient orders are fixed too, since
outside a finite set of primes they are zero, and for a fixed
prime there are just two places. We obtain
$$
             m=a t+m_0,\qquad n=b t+n_0,\qquad
             a,b\ge1,\quad \gcd(a,b)=1 .                      \tag{5}
$$
Indeed two terms of the same $u$-degree cannot tie as
$p^m\to\infty$, and the limiting positive slope is $b/a=\alpha_*$.
All the $t$ are integers. If $p$ varies through distinct primes
we may take $m_0=n_0=0$. If $p$ is fixed, (5) is the usual
parametrization of the integer solutions of one linear equation.

Similarly, if $B\to\infty$, write
$$
             h=c t'+h_0,\qquad j=d t'+j_0,\qquad
             c,d\ge1,\quad \gcd(c,d)=1 .                      \tag{6}
$$
Here two terms of equal $v$-degree cannot tie, so in particular
$\beta$ has a finite limit $d/c$. By §7 this limit is at
least two. Also $A\to\infty$ in both patterns, since $A_0$
grows and $\rho$ is bounded. Thus §7 gives $b/a\ge2$ in the
two-change case and $a/b\ge2$ in the one-change case,
including when $B$ stays bounded.

Choose a positive norm-one element with orders $1,-1$ over
$p$ in the prescribed orientation and zero elsewhere. It exists
since $\mathbf Z[\sqrt2]$ is norm Euclidean, using a generator
of the split prime divided by its conjugate, up to sign.
Raise it to $t$ and multiply by a positive norm-one unit so the
value lies in $[1,(1+\sqrt2)^2)$. Call the result $U$. Do the
same for $q,t'$ to obtain $V$ when (6) applies.

Comparing orders in (1), (5), (6) gives on a subsequence
$$
             u=\eta U^b,\qquad v=\theta V^d,\qquad
             X=\xi U^a V^c                                    \tag{7}
$$
with fixed positive constants in $K$. Indeed the ratios have
fixed finite orders, since nonzero remainders only occur at
fixed primes, and are bounded above and below at both real places.
Thus there are only finitely many possibilities. When $B$ is
bounded take $q,h$ fixed. The same proof then gives
$u=\eta U^b,\ X=\xi U^a$, leaving $v$ free.

In either case we may absorb the constants in $u,v$ into $U,V$
by positive constant rescaling over a fixed number field.
All our points still belong to a fixed number field. The lifts
in (7) are finite over the original curve. We again take a
single geometrically irreducible component with infinitely many
points. Discard its finitely many singular points and pass to
its smooth projective normalization.

## 4. When the second side gcd stays bounded

Now $u=U^b$ and $X=\mu U^a$ for a fixed $\mu>0$. We have
$A_0\to\infty$ and $B$ fixed. The elementary trace estimate
in §7 gives $A^4\ll B^\beta$. Thus $j\to\infty$, and $v$ is
nonconstant. Both $v$ and $1/v$ are units outside the fixed
places above $q$.

We work on the curve given by (2) in $U,v$ and show there
are at least three distinct geometric zeros or poles of $v$
on each component with $v$ nonconstant. By
[Siegel's theorem on integral points](https://link.springer.com/article/10.1007/s00209-022-03030-7)
this suffices. Indeed remove the zeros and poles from the
normalization. This affine curve is finite over the punctured
line via $v$, so its coordinate generators are integral over
the Laurent ring in $v$ after adjoining fixed denominators to
the set of allowed places.

The constant coefficient of the quadratic in $v$ is
$$
               P(U)=(1+\mu^2 U^{2a})U^{2b}-1 .
$$
It has at least four distinct roots. Its derivative away from
zero has simple roots satisfying
$U^{2a}=-b/((a+b)\mu^2)$. A common root also satisfies
$U^{2b}=(a+b)/a$, so there are at most two common roots by
coprimality. The degree is $2(a+b)\ge6$.
Each root gives a smooth point with $v=0$ since the linear
coefficient $-6Xu$ is nonzero there. This proves the claim
if the quadratic is geometrically irreducible.

If it splits over $\mathbf C(U)$, the square root of its
discriminant is an even polynomial. Indeed the discriminant
is even with nonzero constant term. If $a+b$ is odd, the
involution $(U,v)\mapsto(-U,-v)$ interchanges the two rational
roots by the quadratic formula. Thus each component has at
least two zeros and also a pole. If $a+b$ is even, the roots
are even rational functions. They take values $\pm1$ at
zero and infinity, by (2) and its invariance under simultaneous
inversion of $X,u,v$. Hence both the zeros and poles of any
nonconstant root occur in opposite pairs. This completes the
bounded case.

## 5. Disjoint divisors and ramification

It remains to consider $A_0,B\to\infty$, with functions
$$
                  u=U^b,\qquad v=V^d,\qquad X=\mu U^a V^c
                                                               \tag{8}
$$
on the fixed lifted curve. Both $U,V$ are nonconstant. Their
zeros and poles are disjoint. Here are details of the height
argument proving this fact.

On our points before constant rescaling the finite supports
of $U,V$ are disjoint by construction. Both real sizes and
their reciprocals are bounded. Thus for absolute logarithmic
heights, also after rescaling,
$$
       h(UV)=h(U)+h(V)+O(1),\qquad
       h(U/V)=h(U)+h(V)+O(1).
$$
On a fixed curve the ratios of heights of nonconstant functions
along points of unbounded height tend to the ratios of their
degrees. For instance, given functions $f,g$ and integers
$m,n>0$ with $m\deg g>n\deg f$, Riemann–Roch supplies a
nonzero $h_0$ with
$$
            (h_0)+k m(g)_\infty-k n(f)_\infty\ge0
$$
for a fixed large $k$. At each place
$|h_0|\max(1,|f|)^{kn}/\max(1,|g|)^{km}$ is bounded by
this divisor inequality. The bounds are one outside finitely
many places, by extending the maps and the effective divisor
inequality to a proper model after removing finitely many
primes. The product formula gives $n h(f)\le m h(g)+O(1)$.
Taking both directions gives the assertion.

Consequently $\deg(UV)=\deg(U/V)=\deg U+\deg V$.
The first equality excludes opposite orders at a common
zero or pole and the second excludes equal signs. Thus the
supports of the two divisors are disjoint.

At a zero of $U$ write $v_0=\pm1$ for the resulting value of
$v$ from (2). Locally
$$
      v^2-1=-X^2v^2-u^2+6Xuv+X^2u^2(v^2-1).
$$
As $a\ne b$, the order of $v-v_0$ is exactly
$2\min(a,b)\operatorname{ord}U$. The same ramification index
holds for $V$. At poles use simultaneous inversion, and at
zeros and poles of $V$ interchange $U,V$ and $(a,b),(c,d)$.

Let $g_C$ denote the genus and $D_U,D_V$ the degrees.
Riemann–Hurwitz applied to the two functions gives
$$
 \begin{aligned}
 2g_C-2&\ge (4\min(a,b)-2)D_U-2D_V,\\
 2g_C-2&\ge (4\min(c,d)-2)D_V-2D_U .
 \end{aligned}
$$
Indeed the zeros and poles of $U$ have total absolute order
$2D_U$ at at most $2D_U$ points, and similarly for $V$.
Adding gives $g_C\ge1$. By
[Faltings's theorem](https://link.springer.com/article/10.1007/BF01388432)
we need only consider genus one. Then both minima equal one,
$D_U=D_V$, all zeros and poles are simple and each map is
ramified precisely at the zeros and poles of the other, with
index two. By $Xuv=w_3^{-2}$, both $a+b$ and $c+d$ are even.
Thus each larger exponent is odd and at least three.

## 6. The genus-one obstruction

On the curve let
$$
                  T=\frac{dU/U}{dV/V}.
$$
By the ramification just found, $T$ has double poles exactly
at the zeros and poles of $U$ and double zeros exactly at
the zeros and poles of $V$. It is unchanged by simultaneous
inversion.

### Two changes

Here $a=c=1$ and $b,d\ge3$ are odd.
At $U=0$ use $X$ as local parameter and set $V_0=V(0)$,
so $v_0=V_0^d=\pm1$. From (2), since $V=V_0+O(X^2)$,
$$
     \log(v/v_0)=-\tfrac12\log(1+X^2)
          +3[\,b=3\,]\,v_0(\mu V_0)^{-3}X^4+O(X^6).
$$
These logarithms denote formal series at one. Since
$T=(d\log V/d\log X)^{-1}-1$, this gives
$$
       T/d=-X^{-2}-1-1/d
             -12[\,b=3\,]\,v_0(\mu V_0)^{-3}+O(X^2).           \tag{9}
$$
At $U=\infty$ use the inverted functions and $\mu^{-1}$.
At the zeros and poles of $V$ exchange $b,d$ and replace
$T$ by $1/T$. Consequently
$$
                    T/d+1/(bT)+X^2+X^{-2}
$$
has no poles and is constant, say $H$. As $T$ is nonconstant
there is a geometric point with $T=\sqrt{d/b}>0$. It is
outside both divisors, so $dV/V$ is nonvanishing there and
$dX/X=(1+T)dV/V$ is nonvanishing too. The derivative of
$T/d+1/(bT)$ vanishes there. Differentiating $H$ forces
$X^4=1$, giving
$$
                        H=\pm 2+2/\sqrt{bd}.
$$
If either exponent exceeds three, (9) or its transpose gives
$-4/3\le H<-1$, impossible since $bd>9$. If $b=d=3$, then
$v_0=V_0^3$ and (9) gives $H=-4/3-12\mu^{-3}<-4/3$,
again impossible.

### One change

Here $b=c=1$ and $a,d\ge3$ are odd. At $U=0$ we have
$v_0=V_0^d=\pm1$ and $X=\mu U^a V$. Now (2) gives
$$
      \log(v/v_0)=-U^2/2+O(U^4).
$$
Reciprocating its logarithmic derivative with respect to $U$
gives
$$
      T/d=-U^{-2}+O(1).
$$
At poles invert as before. Hence $T/d+U^2+U^{-2}$ is constant.
At $V=0$ it equals two since $U^2=1$ and $T=0$. Thus
$T/d=-(U-U^{-1})^2$. At this same point $U$ has ramification
index two, so the right side has order four. The left side
has order two.

This excludes the remaining genus, completing the proof.

## 7. A lower bound for the limiting ratios

We give the estimates used above, adapting the difference of
squares in [Christian's partial-side argument](https://github.com/keeperxy/magic-squares-of-squares/blob/bbe65030dbc6a426c7478107b20469844f39364d/research/progression-extension/partial.md)
to the variables (1). Only an absolute implied constant is needed.
Write $P=p^k$, $L=P/A$ and $N=q^j=B^\beta$.

Since $v$ has norm one, write $Nv=C+D\sqrt2$ with
$C,D\in\mathbf Z$ and $C^2-2D^2=N^2$. Both $C,D$ are $q$-units
by the two different orders of $Nv$ over $q$. Also $N<C\ll N$
because $v>0$, $v\ne1$ and the real sizes are bounded.
Reduction modulo eight shows $D$ is even.
At the chosen place over $p$, equation (2) gives
$$
 \operatorname{ord}_p(v^2-1)=2\min(m,n)=2g
$$
by $m\ne n$. Thus $D$ has order $2g$ there, by
$2\sqrt2 D=N(v-1/v)$. The coprime positive integers
$(C\pm N)/2$ have product $D^2/2$. In particular for a sign
$\epsilon$ we have positive integers $I,J$ with
$$
    (C+\epsilon N)/2=A^4 I,\qquad (C-\epsilon N)/2=J,
         \qquad A^4 I-J=\epsilon N .
$$
One of $I,J$ is a square and the other twice a square.
Both are $q$-units and $I$ is a $p$-unit. We already have
$A^4\ll N$. By applying the same trace argument to $u$ at
$q$ we obtain $B^4\ll p^n\le P^2/A$.

Take $S=w_1^2+w_2^2-w_3^{-2}$. It has trace six by the
corner identity. At the chosen place over $q$ its order is
$2(\ell-h)$ by the unique minimum, and at the other it is
zero. The two orders over $p$ are both $-2k$, by the unique
minimum and the trace. Therefore
$$
 P^2 S=3P^2+2\sqrt2\,Y,\quad Y\in\mathbf Z,\quad
 p\nmid Y,\quad |Y|\ll P^2,\quad N/B\mid 9P^4-8Y^2 .
$$
Here the factor two in the irrational coefficient follows
from squaring the $w_i$ with odd denominator. Consequently
$$
 N/B\mid 8IY^2-9L^4J
      =I(8Y^2-9P^4)+9L^4\epsilon N .
$$
The difference on the left is a $p$-unit. For
$(I,J)=(i^2,2j_0^2)$ it equals $2((2iY)^2-(3L^2j_0)^2)$,
and for $(I,J)=(2i^2,j_0^2)$ it equals
$(4iY)^2-(3L^2j_0)^2$. As $q\nmid6LJ$, one nonzero factor
must be divisible by
$N/B$. We conclude that
$$
    N/B\ll \sqrt I P^2+L^2\sqrt J\ll L^2\sqrt N,
       \qquad A^2\ll\sqrt N\ll L^2 B.
$$
Combining with $B^4\ll A L^2$ gives $A^7\ll L^{10}$.
For $A\to\infty$ this gives $\liminf r\ge17/10$.
In the two-change case the argument applies symmetrically
to $s$ when $B\to\infty$. In the one-change case $s>r$
already. In particular the claimed lower bounds of two for
the limits of $\rho,\sigma$ hold whenever used above.
