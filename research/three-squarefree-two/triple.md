# Fixing the signed product of the three progression elements

**2026-12-31. Proposed proof and partial reduction, AI-generated and unrefereed.**

Use only the seven positive roots at a large coefficient
corner, with the four corner roots pairwise distinct. Thus
$$
 x^2+z_i^2=2y_i^2\quad(1\le i\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x.
$$
Assume their common gcd is one. Put
$$
 w_i=(\pm z_i+\sqrt2\,y_i)/x,\qquad h=w_1w_2w_3,
 \qquad K=\mathbb Q(\sqrt2).
$$
Each $w_i$ is positive of norm $-1$. The signs are arbitrary.
Simultaneously reversing them inverts $h$ and preserves its
denominator, leaving four orientations up to this operation.

For fixed $h$ there is a genus-two curve **over $\mathbb Q$**
whose rational points recover the septuples up to interchanging
the sides. This gives finiteness without a height bound.
The classical rank method reduces the desired quantitative result
to a bound for the 2-rank of a particular cubic class group in §2.
**That bound is open here.** Section 3 states separate consequences
conditional on two recent global inputs. For a count ordered by
$x$ rather than fixed $h$, [the fourth-power argument](five-eighths.md)
avoids both inputs and the cubic class group. For $x\le Y$ and
prescribed denominator $L$ of $h$, [all three pair products](product-fibers.md)
give the unconditional bound
$\mathcal B(Y)(1+Y^{1/3}/L^{7/9})$ even when $x$ is the least root.

## 1. A genus-two model over the rationals

Write
$$
 c=h^2,\quad A=c+c^{-1},\quad B=\sqrt2(c^{-1}-c),\quad
 S=w_1w_2,\quad V=w_1/w_2,\quad \sigma=w_1+w_2 .
$$
Here $A,B$ are rational. The [product argument](../progression-extension/three-whole.md#2-the-product-of-the-three-elements-is-never-a-unit)
uses only the seven roots and the conditions above. It gives
$h^{\pm1}<(1+\sqrt2)^3$, so $2\le A<198$ and $|B|<280$.
Also $A\ne6$, since otherwise cancellation in the next identity
gives $V=c/S$ or $S/c$, forcing $w_1=h$ or $w_2=h$ and a side
endpoint equal to $x$.

Use $w_3=h/S$ in the corner identity. Then
$$
 (S+S^{-1})(V+V^{-1})=6+c/S^2+S^2/c,\qquad
 \sigma^2=S(V+V^{-1}+2)=\frac{Q(S)}{c(S^2+1)},
$$
where
$$
 Q(S)=S^4+2cS^3+6cS^2+2cS+c^2.
$$
The factor $S$ in the expression for $\sigma^2$ uses
$SV=w_1^2$ and $S/V=w_2^2$.
Conjugation takes $S$ to $1/S$ and $\sigma$ to $-\sigma/S$.
Consequently
$$
 T=\frac{S-1}{\sqrt2(S+1)},\qquad
 Y=\frac{8\sigma(S^2+1)}{\sqrt2(S+1)^3}
$$
are rational. Substituting $S=(1+\sqrt2 T)/(1-\sqrt2 T)$ gives
$$
 \begin{aligned}
 Y^2&=\frac{32(S^2+1)Q(S)}{c(S+1)^6}=f(T),\\
 f(T)&=(1+2T^2)
  \big[A+10+4BT+(12A-24)T^2+8BT^3+(4A+8)T^4\big].
 \end{aligned}                                                  \tag{1}
$$
For example the quartic factor is $(1-\sqrt2 T)^4 Q(S)/c$.
The discriminants and common-root test are
$$
 \begin{aligned}
 \operatorname{disc}Q&=-432c^4(c+1)^2(c^2-6c+1),\\
 Q(\pm\sqrt{-1})&=c^2-6c+1,\\
 \operatorname{disc}f&=2^{41}3^3(A+2)(A-6)^5 .
 \end{aligned}                                                  \tag{2}
$$
The first line follows by the quartic discriminant formula.
For the last, the discriminant of $(S^2+1)Q$ is
$-4\operatorname{disc}(Q)(c^2-6c+1)^4$. The binary sextic
substitution uses determinant $2\sqrt2$ and scalar $1/(2c)$,
so multiplies this by $(2\sqrt2)^{30}(2c)^{-10}$.
Thus (1) has six distinct branch points and genus two.

Given $T,Y$ from a septuple, recover $S$ and
$$
                \sigma=\frac{\sqrt2 Y}{2(1-\sqrt2 T)(1+2T^2)}.
$$
The roots of $U^2-\sigma U+S$ give the two sides, and $h/S$
gives $w_3$. Reading their coordinates gives $z_i/x$ up to sign
and $y_i/x$ exactly. Positivity and primitivity fix the scale.
Thus at most two ordered septuples give the same point for fixed
$h$. Finiteness follows from Faltings' theorem.

## 2. A classical reduction to one cubic algebra

Let $D\ge1$ be any integer with $Dh$ integral. Put
$$
 a=(h-h^{-1})/2\in\mathbb Q,\qquad
 E_h=\mathbb Q[Z]/(Z^3-3Z-2a^2),\qquad
 r_h=\dim_{\mathbb F_2}\operatorname{Cl}(E_h)[2],
$$
using the product of the ordinary ideal class groups of the field
factors. Then the number for this $h$ is at most
$$
       \exp\!\left(O\left(\frac{\log(3D)}{\log\log(3D)}
                              +r_h\right)\right).                \tag{3}
$$

To see where this algebra occurs, write $s_1,\ldots,s_4$ for
the roots of $Q$. The three partitions into pairs have coordinates
$$
           Z=\frac{s_i s_j+s_k s_l}{2c}-1 .
$$
Indeed the three values $u=s_i s_j+s_k s_l$ satisfy the
resolvent $u^3-6cu^2-4c^2(c^2-6c+1)=0$ by the elementary
symmetric functions. Substitution of $u=2c(Z+1)$ and
$A=4a^2+2$ gives precisely the cubic defining $E_h$.
It is separable since its discriminant is $108(1-a^4)$ and
$A\ne6$.

This describes the Galois action on pairings of the **rational
model's** four quartic branch points. For an automorphism
negating $\sqrt2$, transporting the conjugate points back via
$S=(1+\sqrt2 T)/(1-\sqrt2 T)$ inverts each conjugate $s_i$.
Simultaneously $c$ is replaced by its inverse. Since
$\prod_i s_i=c^2$, simultaneous inversion leaves the displayed
pairing coordinate unchanged. The identification is therefore
equivariant over $\mathbb Q$.

Let $J$ be the Jacobian in (1). Its $J[2]$ consists of even
subsets of the six branch points modulo complements, as in
[the branch-point proof](count.md#2-a-rank-bound-from-the-branch-points).
Parity of intersection with the roots of $1+2T^2$ gives a
trivial one-dimensional quotient. Its kernel contains the trivial
line represented by that pair. The remaining two-dimensional
factor has as nonzero elements the three pairings of the other
four points. It is the sum-zero submodule of the permutation
module on the three roots of the cubic, a direct summand since
three is odd.

Let $\Sigma$ consist of the prime divisors of the nonzero integer
$6D^5(A+2)(A-6)$. This includes the primes of $6D$, since both
$D^2 A$ and $D^2 B$ are integral. Its absolute value is $O(D^5)$,
so $|\Sigma|=O(\log(3D)/\log\log(3D))$. Outside $\Sigma$ the
sextic is integral with invertible discriminant and leading
coefficient by (1)–(2). The curve and $J$ have good reduction
there, and the pairing action is unramified.

Use the same [Kummer injection and cohomology sequences](count.md#2-a-rank-bound-from-the-branch-points)
over $\mathbb Q$. The two trivial factors cost at most
$2(1+|\Sigma|)$ dimensions. By Shapiro's lemma, the permutation
module contributes at most the sum over field factors $L$ of
$E_h$ of the dimensions of the quadratic characters of $L$
unramified outside the places above $\Sigma$ and infinity.
Each such character comes from a square class with even orders
off $\Sigma$. The parities at places over $\Sigma$ cost at most
$[L:\mathbb Q]|\Sigma|$ dimensions. A class of even orders
everywhere finite gives a principal ideal that is a square, hence
a class in $\operatorname{Cl}(L)[2]$, with kernel represented
by units. Units cost at most $[L:\mathbb Q]$ dimensions.
It follows that
$$
                     \operatorname{rank} J(\mathbb Q)
                         \le 5(1+|\Sigma|)+r_h.
$$
Applying [Dimitrov, Gao and Habegger, Theorem 1.1](https://arxiv.org/pdf/2001.10276#page=1)
in genus two over $\mathbb Q$ proves (3).

If the cubic is reducible, only rational and quadratic fields
occur. For a quadratic field, every ideal class of order dividing
two is invariant under conjugation. Write $\bar I=\alpha I$,
so $N\alpha=\pm1$. Up to at most two cosets one can take
$N\alpha=1$, by dividing two representatives of negative sign.
Then $\alpha=\beta/\bar\beta$ by Hilbert 90, so $\beta I$ is
invariant. Such ideals are generated modulo rational ideals by
ramified primes, all above $\Sigma$. This absorbs $r_h$ into
the first term of (3).

In fact only finitely many $h$ can have a reducible cubic.
Write $h=a+b\sqrt2$, so $a^2+1=2b^2$. A rational root $Z$
would give $(Z-1)^2(Z+2)=4b^2$. Since $b\ne0$, putting
$t=2b/(Z-1)$ yields
$$
                2a^2=(t^2-2)(t^4-4t^2+1).
$$
This fixed sextic is squarefree, so Faltings' theorem gives
finitely many $a$ and hence finitely many $h$. For an irreducible
cubic the argument leaves the 2-rank of that field uncontrolled.

## 3. Conditional uniform count and effective height

This section **assumes** the following two statements in the
[pinned Sernau library](../global-height/verification.md).
Their formal proofs have not been checked here. The deductions
need no rank estimate.

* [Uniform Mordell](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Mordell.lean#L34-L47)
  gives at most $\operatorname{ack}(11,4)$ rational points on
  the smooth projective model of (1), since $g=2$ and the field
  degree is one. This same bound holds for the ordered septuples
  at fixed $h$. Indeed $Y>0$ in (1) for every such septuple,
  and each point used comes with a distinct point $(T,-Y)$,
  offsetting the two possible orders of the sides.
  By the [ideal-order count](ratios.md#1-three-types-of-genus-three-curves)
  there are only $\exp(O(\log(3D)/\log\log(3D)))$ possible $h$
  with $Dh$ integral and both real absolute values bounded as
  above. Under this input the same bound therefore holds for all
  the corresponding septuples together.
* [Effective superelliptic Mordell](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Mordell.lean#L165-L177)
  with exponent two and degree six gives
  $$
       \max\{h_{\rm Weil}(T),h_{\rm Weil}(Y)\}
       \le H=90^{2\cdot10^8}\log(6000D^2)+90^{10^{15}} .
  $$
  Indeed the coefficients of $f$ in increasing order are
  $A+10,4B,14A-4,16B,28A-40,16B,8A+16$. Each has absolute
  value below 6000 and denominator dividing $D^2$.

For the height consequence write $T=m/n$, $Y=u/v$ in lowest
terms with positive denominators, and put $R=n^2-2m^2$,
$P=n^2+2m^2$. Then $R\ne0$, $|R|,P\le3e^{2H}$ and
$$
 S=(n+\sqrt2 m)^2/R,\qquad
 \sigma=\sqrt2\,u n^3(n+\sqrt2 m)/(2v RP).
$$
Thus $L=2Dv|R|P$ clears $S,\sigma$ and $h/S$.
The first two elements $Lw_i$ are integral as roots of the
monic polynomial with coefficients $-L\sigma,L^2 S$.
Also $Lw_3$ is integral. Since $\mathcal O_K=\mathbb Z[\sqrt2]$
and the septuple is primitive, $x\mid L$. Consequently
$$
                     \log x\le\log(18D)+5H.
$$
