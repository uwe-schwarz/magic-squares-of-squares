# One progression gcd carrying both primes of a large corner

**2026-12-31. Proposed AI-generated proofs, unrefereed.** There is no
search, height cutoff or assumption on the center primes. This note
does **not** exclude the case it studies. It proves where the
exceptional prime powers must sit, and derives residue and height
restrictions from that.

The [full-power exclusion](../full-double-support/) now shows
that both exponents in this gcd must be strictly partial.
The [elementary descent](halves.md) also gives
$\min(e/k,f/l)<1/2$.
The [side quadrics](common-side.md), [diagonal quartics](common-diagonal.md)
and [unit calculation](cube.md) sharpen this to
**$\min(e/k,f/l)<1/3$**, with no upper limit on the exponents.
For a side, [six additional quadrics](side-quarters.md) and
[the equality case](side-fourth.md) give a strict quarter bound.
One common bound is
$$
                    \boxed{\min(e/k,f/l)<1/5}.
$$
The [side proof](side-fifths.md) uses sixteen sextics. The
[diagonal proof](diagonal-fifths.md) uses four forms of degree
sixteen. Both check finite coefficient identities valid for all
input exponents, independently of the earlier third bound.
The [diagonal estimate of one seventh](diagonal-sevenths.md)
is a step toward a common **one-twentieth bound**.
The [side proof](side-twentieths.md) uses sixteen Laurent forms,
and the [diagonal proof](diagonal-twentieths.md) uses eight.
For $M=\gcd(G,x/G)$ the required inputs are
[$M>20000$ on a side](small-support.md) and
[$M>10^6$ on the diagonal](small-diagonal.md).

A second family of forms gives the stronger conclusion
$$
                       \boxed{\max(e/k,f/l)<1/20}
$$
on [a side](side-slopes/high.md) and on
[the diagonal](diagonal-strips.md). These arguments handle an
unbounded slope by proving that entire coefficient series vanish.
In particular $k,l\ge21$. A [further interval](common-interval.md)
gives $\min(e/k,f/l)<1/64$ and hence $k+l\ge86$.

For a side the [uniform bound](../double-series/height.md)
is $\log\log x<600$, even if only the seven incident roots are
required. A [Laurent reduction](../double-reduction/) and
[analysis of the boundary](../double-boundary/) handle bounded
ratios. The [large-ratio argument](../double-series/) uses two
different truncations to avoid a possible cancellation at 2.

For a diagonal, [interpolation on a conic with two targets](../diagonal-jets/quotient.md)
gives $\log\log x<780$ for all shares and either pair of midpoint
signs. This includes the [bounded-ratio reduction](../diagonal-reduction/)
and the [unused midpoint sign](../diagonal-boundary/) on the
resulting curves.
For more than two primes, the [two-midpoint construction](../diagonal-jets-multiple/)
gives a bound under explicit conditions on the orientations,
midpoint signs and shares. A [small additional factor](../diagonal-jets-multiple/exceptions.md)
may have completely independent signs.

## Setting

Use the notation of the [two-prime theorem](../progression-extension/two-primes.md).
In a primitive grid of nine distinct positive squares let
$x\in\{c,d\}$ be one of the two largest coefficient corner roots and
suppose
$$
                    x=p^kq^l,\qquad P=p^k,\quad Q=q^l,
$$
with distinct primes $p,q$. Write $z_1,z_2$ for the neighbors of $x$,
$z_3$ for its opposite, $y_m$ for the midpoint roots and
$G_m=\gcd(x,z_m)=\gcd(x,z_m,y_m)$. Assume that exactly one of the
three $G_m$ is nontrivial, say $G_t$, and that **both** primes divide it:
$$
       G_t=p^eq^f,\qquad 1\le e\le k,\quad 1\le f\le l,\quad (e,f)\ne(k,l).
$$
The last condition holds because $z_t<\sqrt2x$ is not a multiple of $x$.
Call the other two lines $i,j$; they are primitive. Recall that all
primes of $x$ are $\pm1\bmod 8$, that $z_3<x$, and that
$z_m<\sqrt2x$ for every $m$.

Put $\lambda=1+\sqrt2$, $w^*=\sqrt2+\sqrt3$ and
$w_m=(\pm z_m+\sqrt2y_m)/x$, of norm $-1$. Reversing the sign of $z_m$
inverts $w_m$, and $1/w^*<w_m<w^*$ in either case.

## Results

* **Lemma 1 (factorization).** There are coprime integers $R,H$ and
  coprime integers $A,B$, and a sign $\nu$, with
  $$
  R^2-2H^2=\nu Q^2,\qquad A^2-2B^2=-\nu P^2,
  $$
  $$
  z_i^2=(RA+2HB)^2,\quad z_j^2=(RA-2HB)^2,\quad
  y_i^2=(RB+HA)^2,\quad y_j^2=(HA-RB)^2 .
  $$
  Here $q\nmid RH$, $p\nmid AB$, all of $R,H,A,B$ are nonzero, and
  $\max(|R|,|H|)<\sqrt3\,Q$, $\max(|A|,|B|)<\sqrt3\,P$.
* **Theorem 2 (cross-divisibility).** The $p$-part of $G_t$ is
  absorbed by the $q$-supported pair $(R,H)$, and the $q$-part by the
  $p$-supported pair $(A,B)$.
  * If $t$ is a **side**, then $p^{2e}$ divides $R$ or $H$, and
    $q^{2f}$ divides $A$ or $B$. Equivalently
    $y_i\equiv\pm y_j\bmod p^{2e}$ and $y_i\equiv\pm y_j\bmod q^{2f}$.
  * If $t$ is the **diagonal**, then $p^{2e}\mid R^2+2H^2$ and
    $q^{2f}\mid A^2+2B^2$.

  In both cases the divisibility is exact when the prime is partial
  in $G_t$ ($e<k$, resp. $f<l$): the valuation of $RH$, resp.
  $R^2+2H^2$, is then exactly $2e$, and similarly at $q$.
* **Corollary 3 (residues at the diagonal).** If $t$ is the diagonal,
  then $p\equiv q\equiv1\pmod 8$.
* **Corollary 4 (height at a side).** If $t$ is a side, then
  $$
     p^{2e}<\sqrt3\,q^l,\qquad q^{2f}<\sqrt3\,p^k,\qquad
     G_t^2<3x .
  $$
  If moreover one prime is full in $G_t$, the corner is strongly
  unbalanced: $e=k$ gives $p^{2k}<\sqrt3\,q^l$ and
  $q^{4f}<3\sqrt3\,q^l$, while $f=l$ gives $q^{2l}<\sqrt3\,p^k$ and
  $p^{4e}<3\sqrt3\,p^k$.
* **Proposition 5 (diagonal cofactors).** If $t$ is the diagonal,
  neither $R^2+2H^2$ nor $A^2+2B^2$ is a perfect square. In particular
  $R^2+2H^2\ne p^{2e}$ and $A^2+2B^2\ne q^{2f}$.
* **Proposition 6 (residues).** For a partial prime, the cofactors left
  after removing the exceptional power satisfy explicit quadratic
  residue conditions modulo $p$ and $q$; see §4.

Section 5 explains why these restrictions do not close the case.

## 1. Proof of Lemma 1

Choose the sign of $z_j$ so that $w_i,w_j$ have the same orders at the
two places over $q$. Both are $\pm l$ there since the lines are
primitive. If they also had the same orders over $p$, then $w_i/w_j$
would be a unit. The [primitive trace calculation](../double-series/README.md#1-the-common-variable-and-height-recurrence)
rules this out using just the seven roots. So at the places over $p$ the orders of
$w_i$ are $(k,-k)$ and those of $w_j$ are $(-k,k)$.

Hence $w_iw_j$ has orders $0$ over $p$ and $(2l,-2l)$ over $q$, and
$w_i/w_j$ has orders $(2k,-2k)$ over $p$ and $0$ over $q$. Let
$\pi,\varpi$ generate one prime over $q$, resp. $p$, in the principal
ideal domain $\mathbb Z[\sqrt2]$. Then
$$
 w_iw_j=\eta\,(\pi/\bar\pi)^{2l},\qquad
 w_i/w_j=\eta'\,(\varpi/\bar\varpi)^{\pm2k}
$$
with units $\eta,\eta'$. Both left sides are totally positive, as
$\bar w_m=-1/w_m$. So $\eta,\eta'$ are totally positive, hence even
powers of $\lambda$. Thus $w_iw_j=\sigma^2$ and $w_i/w_j=\tau^2$ with
$\sigma,\tau>0$, $\sigma$ supported at $q$ with orders $\pm l$ and $\tau$
supported at $p$ with orders $\pm k$. Then $\sigma\tau=w_i$, as both
are positive with the same square, and $\sigma/\tau=w_j$. Both $\sigma$
and $\tau$ have norm $\pm1$, and the product of their norms is
$N(w_i)=-1$. Put
$$
            R+H\sqrt2=Q\sigma,\qquad A+B\sqrt2=P\tau .
$$
The first element is $\pm\lambda^n\pi^{2l}$, integral with orders
$2l,0$ over $q$ and a unit elsewhere. So no rational prime divides it:
$\gcd(R,H)=1$ and $q\nmid RH$. Its norm is $\nu Q^2$ with $\nu=N(\sigma)$.
The same holds for $A+B\sqrt2$ with norm $-\nu P^2$.

Now $\pm z_i+\sqrt2y_i=x\sigma\tau=(R+H\sqrt2)(A+B\sqrt2)$, and
$$
 \pm z_j+\sqrt2y_j=x\sigma/\tau=(R+H\sqrt2)\frac{P^2}{A+B\sqrt2}
                  =-\nu(R+H\sqrt2)(A-B\sqrt2).
$$
Comparing coefficients gives the four squares. A direct expansion
confirms $2y_m^2-z_m^2=-(R^2-2H^2)(A^2-2B^2)=x^2$ for $m=i,j$. The four
coordinates are nonzero: $H=0$ or $B=0$ would make $Q$ or $P$ equal to
1, and $R$, $A$ are odd. Finally
$R=Q(\sigma+\nu\sigma^{-1})/2$ and $H\sqrt2=Q(\sigma-\nu\sigma^{-1})/2$.
Since $\sigma^2=w_iw_j\in(w^{*-2},w^{*2})$, we get
$|R|,\sqrt2|H|<Q(w^*+w^{*-1})/2=\sqrt3\,Q$. The bounds for $A,B$ follow
in the same way from $\tau^2=w_i/w_j$. $\square$

## 2. Proof of Theorem 2

**Side.** Let $t$ be a side. Then one of $i,j$ is the other side and
the other is the diagonal. The corner identity
$z_t^2+z_{\rm side}^2=x^2+z_{\rm diag}^2$ gives, with $M=RHAB$ and
some sign $\epsilon$,
$$
 z_t^2=x^2-8\epsilon M,\qquad y_t^2=x^2-4\epsilon M,          \tag{1}
$$
because $(RA+2HB)^2-(RA-2HB)^2=8M$. Now $v_p(x^2)=2k$. If $e<k$, then
$v_p(z_t^2)=2e<2k$ and so $v_p(M)=2e$. If $e=k$, then
$v_p(8M)\ge 2k$. In both cases $p^{2e}\mid M$, with equality of the
valuation if $e<k$. As $p\nmid AB$ and $\gcd(R,H)=1$, the power
$p^{2e}$ divides exactly one of $R,H$. Symmetrically $q\nmid RH$
gives $q^{2f}\mid AB$, hence $q^{2f}$ divides $A$ or $B$. Since
$y_i\mp y_j$ equals $2RB$ or $2HA$ up to sign, the reformulation
follows.

**Diagonal.** Let $t$ be the diagonal, so $i,j$ are the two sides and
$$
         2y_t^2=x^2+z_t^2=z_i^2+z_j^2,\qquad
         y_t^2=(RA)^2+(2HB)^2 .                                 \tag{2}
$$
Let $\rho\in\mathbb Z_p$ with $\rho^2=2$. In $(A-\rho B)(A+\rho B)=-\nu
p^{2k}$ the two factors have the unit sum $2A$, so one is a unit and
$A\equiv\pm\rho B\bmod p^{2k}$. Substitution in (2) gives
$$
        y_t^2\equiv 2B^2(R^2+2H^2)\pmod{p^{2k}} .
$$
As $p\nmid 2B$, we get $\min(v_p(R^2+2H^2),2k)=\min(2v_p(y_t),2k)$. By
$2y_t^2=x^2+z_t^2$, $v_p(y_t)=e$ if $e<k$ and $v_p(y_t)\ge k$ if $e=k$.
The statement at $p$ follows. At $q$ use $R\equiv\pm\rho'H\bmod q^{2l}$,
$\rho'^2=2$ in $\mathbb Z_q$, which gives
$y_t^2\equiv2H^2(A^2+2B^2)\bmod q^{2l}$. $\square$

## 3. The corollaries

**Corollary 3.** We have $p\nmid H$, since otherwise $p$ would divide
$R$ as well. So $p\mid R^2+2H^2$ makes $-2$ a square modulo $p$, and
$p\equiv1,3\bmod8$. Together with $p\equiv\pm1\bmod8$ this gives
$p\equiv1\bmod8$. At $q$ use $q\nmid B$ and $q\mid A^2+2B^2$. $\square$

**Corollary 4.** A nonzero integer divisible by $p^{2e}$ has absolute
value at least $p^{2e}$. Theorem 2 and Lemma 1 give
$p^{2e}\le\max(|R|,|H|)<\sqrt3\,Q$ and $q^{2f}<\sqrt3\,P$. Multiply.
For $e=k$ combine $P^2<\sqrt3\,Q$ with $q^{4f}<3P^2$; for $f=l$ argue
symmetrically. $\square$

At $x=d$ all three incident roots are below $x$ and the same argument
gives the constant $\sqrt2$ in place of $\sqrt3$, so $G_t^2<2x$.

**Proposition 5.** Suppose $R^2+2H^2=S^2$. With
$R^2-2H^2=\nu Q^2$ we get $R^4-4H^4=\nu(QS)^2$. Put $u=R^2/H^2$ and
$\omega=QS/H^2$, so $u^2-4=\nu\omega^2$. Then
$$
     X=\nu u,\qquad Y=R\omega/H
$$
satisfies $Y^2=u\,\omega^2=X^3-4X$. This is the curve $D_3$ of
[§5 of the two-prime theorem](../progression-extension/two-primes.md#5-three-elementary-rational-point-calculations),
whose rational affine points are $(0,0),(\pm2,0)$. But $|X|=R^2/H^2$
is a nonzero rational square, so $X\notin\{0,\pm2\}$. The same applies
to $A^2+2B^2$ with $A^2-2B^2=-\nu P^2$. $\square$

Consequently, writing $R^2+2H^2=c_\sigma p^{2e}$ and $A^2+2B^2=c_\tau
q^{2f}$ at the diagonal, neither cofactor is a square. Reduction modulo
16 shows $c_\sigma\equiv1\bmod16$ for $\nu=1$ and $c_\sigma\equiv3\bmod8$
for $\nu=-1$, with the opposite pattern for $c_\tau$. So one of the
two cofactors is at least 3 and the other at least 17.

## 4. Reformulations and residue conditions

The pair $(R,H)$ depends only on $q$ and the pair $(A,B)$ only on $p$,
up to the unit. Theorem 2 can be read as two congruences of
Wieferich type in $\mathbb Z[\sqrt2]$:
$$
 \sigma^4\equiv\epsilon_t\pmod{p^{2e}},\qquad
 \tau^4\equiv\epsilon_t\pmod{q^{2f}},\qquad
 \epsilon_t=\begin{cases}1,&t\text{ a side,}\\-1,&t\text{ the diagonal.}\end{cases}
$$
Indeed $\sigma^2-\sigma^{-2}=4\sqrt2RH/Q^2$ and
$\sigma^2+\sigma^{-2}=2(R^2+2H^2)/Q^2$. Thus an element supported at one
prime has multiplicative order dividing 4 or 8 modulo a power of the
other prime. At a side that modulus is below $\sqrt3$ times the height
of the element.

For $\nu=-1$ the triple $(R,H,Q)$ is itself an arithmetic progression
of squares $R^2,H^2,Q^2$ with prime-power endpoint $Q$, and for $\nu=1$
the triple $(A,B,P)$ is one. At a side Theorem 2 then places $p^{2e}$
(for $\nu=-1$), resp. $q^{2f}$ (for $\nu=1$), on the other endpoint or
on the midpoint of that progression.

**Proposition 6 (residue conditions for a partial prime).** Let
$x'=x/G_t$, $y'=y_t/G_t$, $z'=z_t/G_t$; then $\gcd(x',y')=1$.

* At a side, let $e<k$. Fix $\rho\in\mathbb Z_p$ with $\rho^2=2$ and
  $A\equiv\rho B\bmod p^{2k}$, as in §2. Then $-\epsilon\rho\,RH/p^{2e}$
  is a nonzero square modulo $p$, with $\epsilon$ from (1).
  Symmetrically, for $f<l$ fix $\rho'\in\mathbb Z_q$ with
  $R\equiv\rho'H\bmod q^{2l}$; then $-\epsilon\rho'AB/q^{2f}$ is a
  nonzero square modulo $q$.
* At the diagonal, write $R^2+2H^2=c_\sigma p^{2e}$ and
  $A^2+2B^2=c_\tau q^{2f}$. If $e<k$, then $c_\sigma$ is a nonzero
  square modulo $p$. If $f<l$, then $c_\tau$ is a nonzero square
  modulo $q$.

*Proof.* At a side, (1) gives $x'^2-y'^2=4\epsilon\,(RH/p^{2e})(AB/q^{2f})$,
where both quotients are integers. If $e<k$ then $p\mid x'$, $p\nmid y'$
and $p\nmid RH/p^{2e}$ by the exactness in Theorem 2. Reduce modulo $p$
using $AB\equiv\rho B^2$. The case of $q$ is the same with
$RH\equiv\rho'H^2$. At the diagonal, (2) and Lemma 1 give
$(R^2+2H^2)(A^2+2B^2)=x^2+2y_t^2$, so
$c_\sigma c_\tau=x'^2+2y'^2$. Modulo $p$ this is $2y'^2$, a nonzero
square as $p\equiv1\bmod8$, while $c_\tau q^{2f}\equiv4B^2$. Hence
$c_\sigma$ is a square modulo $p$. The case of $q$ is symmetric with
$c_\sigma p^{2e}\equiv4H^2\bmod q$. $\square$

For $p\equiv1\bmod8$ the condition at a side involves the quartic
character of 2 modulo $p$, since both square roots of 2 then have the
same quadratic character. For $p\equiv7\bmod8$ they have opposite
characters, and the condition couples the sign $\epsilon$, the root
$\rho$ selected by $A/B$ and the residue of $RH/p^{2e}$.

## 5. Why this does not close the case

In the two-prime theorem the third element $w_t$ was tied to $w_i,w_j$
by a unit, which left three exponents. Here $w_i,w_j,w_t$ have orders
$(\pm k,\pm l)$, $(\mp k,\pm l)$ and $(\pm(k-e),\pm(l-f))$ at the
primes over $p$ and $q$. The group of positive elements of norm $\pm1$
supported at $p,q$ has rank three, while the orders only see a rank
two quotient. The relation forced by the orders is
$$
 w_t^{kl}=\lambda^{n}\,\tau^{\pm l(k-e)}\sigma^{\pm k(l-f)} ,
$$
and the real bounds only give $|n|=O(kl)$. So there is no analogue of
the finite exponent list (1) of the two-prime note.
The corner identity becomes one $S$-unit equation in $\sigma,\tau,w_t$,
$$
 \operatorname{Tr}(w_t^2)=6-\epsilon(\sigma^2-\sigma^{-2})(\tau^2-\tau^{-2})
 \quad\text{(side)},\qquad
 \operatorname{Tr}(w_t^2)=\operatorname{Tr}(\sigma^2)\operatorname{Tr}(\tau^2)-6
 \quad\text{(diagonal)},
$$
and all results above are its consequences at the places over $p$, $q$
and infinity. The available real-place bounds are balanced: the
signed-norm alignment of the [prime-power note](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
at $q$, and at $p$ after reversing $z_j$, give only
$Q\lesssim q^fP^2$ and $P\lesssim p^eQ^2$, which are compatible with
Corollary 4. A contradiction needs an input of a different kind, for
example a quadratic-character relation between the cofactors
$RH/p^{2e}$ and $AB/q^{2f}$ at a side, where the line $t$ forces
$$
  x'^2-y'^2=4\epsilon\,\frac{RH}{p^{2e}}\cdot\frac{AB}{q^{2f}},\qquad
  x'=x/G_t,\ y'=y_t/G_t .
$$
