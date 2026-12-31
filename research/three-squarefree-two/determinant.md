# Counting by a congruence at the omitted primes

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $x,z_1,z_2,z_3,y_1,y_2,y_3$ be primitive positive integers
satisfying
$$
 2y_i^2=x^2+z_i^2\quad(1\le i\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
Assume the four corner roots $x,z_1,z_2,z_3$ are distinct.
These are seven roots from a proper grid at either large
coefficient corner $x=c,d$. We need no other midpoint condition.

**Theorem.** The number of these septuples with $x\le Y$, for
$Y\ge3$, is at most
$$
                Y^{2/3}\mathcal B(Y),\qquad
 \mathcal B(Y)=\exp\!\left(O\!\left(\frac{\log Y}{\log\log(3Y)}\right)\right).
$$
The implicit constant can change at each occurrence. There are no
restrictions on the multiplicities of primes or their sharing.
In fact if the product of the powers $p^d\parallel x$ with $d\ge2$
is at least $R_0\ge1$, the bound improves by a factor $R_0^{1/6}$.
Section 4 saves a further power whenever a positive fraction
of the logarithmic weight lies on simple unshared primes.

The point is that a prime omitted from the denominator of a quotient
can still prescribe its value modulo the square of that prime.
Combining §4 with [the signed triple product](five-eighths.md)
lowers the exponent to $5/8$.

## 1. The supports of two quotients

Use $K=\mathbf Q(\sqrt2)$ and $w_i=(z_i+\sqrt2\,y_i)/x$.
The $w_i$ have norm $-1$ and are positive. They and their inverses
are below $\sqrt2+\sqrt3$ because $z_i<\sqrt2 x$. Replacing $w_i$
by its inverse changes the sign of $z_i$ in this formula.

The [local corner calculation](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
applies to the seven roots. Indeed $x$ is odd by primitivity.
At most one $z_i$ can share any prime of $x$, by the corner
identity and primitivity. Thus every prime of $x$ splits in $K$,
using a line with $p\nmid z_i$. At $p^d\parallel x$ the two
orders of $w_i$ are $\pm(d-v_p((x,z_i)))$, by factoring the
norm after removing the common power. All other finite orders
are zero.

In §§1–3 we use the [fixed-denominator bound](ratios.md#1-three-types-of-genus-three-curves)
for one $w_i$ or the quotient of two independently oriented
elements. Each fixed value coming from $x\le Y$ gives at most
$\mathcal B(Y)$ septuples, since its denominator divides $x^2$.
The equations, genus and rank arguments there only use these
seven roots. Once the three oriented elements are known the
ratios $z_i/x,y_i/x$ follow, and primitivity determines the scale.

Factor
$$
 x=R P H_1H_2H_3,\qquad
 R=\prod_{\substack{p^d\parallel x\\ d\ge2}}p^d,\qquad
 A=\operatorname{rad}(R)\le\sqrt R .
$$
Among primes $p\parallel x$, put those dividing $z_i$ into $H_i$
and the remaining ones into $P$. Empty products are one. Choose
$h$ with $H=H_h$ largest, and let $i,j$ be the other two indices,
taking $j=3$ if $h$ is a side. Write
$$
                 U=H_iH_j\le H^2,\qquad
                 V_+=w_i/w_j,\quad V_-=w_iw_j .
$$
At every prime of $U$ each $V_\pm$ has orders $\pm1$.
At every prime of $HP$ exactly one quotient has order zero and
the other has absolute order two. For each choice of quotient
write $B_\pm$ for the product of primes of $HP$ where its order
is nonzero and $D_\pm$ for the product of primes of $H$ where
its order is zero. Thus
$$
                  B_+ B_-=HP,\qquad D_+D_-=H.                 \tag{1}
$$
Primes of $R$ may have any admissible orders, including zero.

## 2. Recovering a condition at the omitted primes

Use one of the two choices, writing $V=V_\pm$, $B=B_\pm$,
$D=D_\pm$. Write $w'_j=w_j$ or $w_j^{-1}$ so that
$V=w_i/w'_j$, and set $S=w_iw'_j$. Put $\epsilon=1$ if $h=3$
and $\epsilon=-1$ otherwise. Since $w_l^2+w_l^{-2}=2+4z_l^2/x^2$,
the corner identity gives
$$
          (S+\epsilon/S)(V+\epsilon/V)
                          =6+\epsilon(w_h^2+w_h^{-2}).
$$
At either place over $p\mid D$, $w_h$ is a unit and $S$ has
absolute order two. Thus $V+\epsilon/V$ has order at least two,
so
$$
                        V^2\equiv-\epsilon\pmod{p^2}            \tag{2}
$$
at a chosen place over $p$. There are at most two roots modulo
$p^2$ since $p$ is odd.

We isolate the simple orders at $U$. For each $p\mid U$ take
the prime ideal at which $V$ has order one. Choose a generator
$\gamma=a+b\sqrt2$ of their product in $\mathbf Z[\sqrt2]$,
a principal ideal ring. Multiplication by powers of $1+\sqrt2$
allows
$$
           |N_{K/\mathbf Q}(\gamma)|=U,\qquad
                         |a|,|b|\ll\sqrt U
$$
by balancing the two real absolute values. Now
$$
                V=C\,\gamma/\bar\gamma .
$$
The finite orders of the norm-one element $C$ are supported on
$AB$. Its two real absolute values are bounded above and below
by positive absolute constants.

For each fixed $A,B$ there are at most $\mathcal B(Y)$ possible
$C$, even with the exponents in $R$ unknown. Indeed, over each
prime $p$ of $A$ an absolute order is at most $2v_p(R)$.
Here $m=\omega(A)=O(\log Y/\log\log(3Y))$,
by the factorial bound on a product of distinct primes.
Separate primes $\le\sqrt{\log Y}$, which have at most
$O(\log Y)$ choices each, from larger ones, where the sum of
the orders is $O(\log Y/\log\log(3Y))$. The latter lists,
including zeros, cost at most two to the power of this sum plus
$m$, by counting weak compositions. Including signs and the
fixed absolute orders at $B$ still costs $\mathcal B(Y)$.
Once the orders are fixed there are only boundedly many unit
multiples by the real bounds.

For fixed $C,D$, choose a root $\eta$ of (2) at one place above
each prime of $D$. Since $D$ is coprime to $ABU$ we obtain
$$
                 (C-\eta)a+\sqrt2(C+\eta)b\equiv0\pmod{p^2}
                          \qquad(p\mid D).
$$
At least one coefficient is a unit. Hence for two distinct
projective slopes $[a:b],[a':b']$ with the same choices,
$$
                        D^2\mid ab'-a'b\ne0.                    \tag{3}
$$
For $U$ in a dyadic interval $[U_0,2U_0)$ there are therefore
$O(1+U_0/D^2)$ possible slopes per choice. Indeed on $|a|\ge|b|$
the fractions $b/a$ lie in $[-1,1]$ and have spacing
$\gg D^2/U_0$ by (3). Use $a/b$ on the other chart. The argument
also works for $D=1$. The number of choices of roots is at most
$2^{\omega(D)}\le\mathcal B(Y)$. Each slope determines $V$ for the
given $C$.

## 3. Combining the projections

Group the septuples by $h$ and dyadic intervals for
$R,A,P,H,U,B_+,B_-,D_+,D_-$. The number of groups is bounded
by a fixed power of $\log(2Y)$. In a nonempty group denote its
size by $n$ and use the parameters of any one member for the
bounds below, which only changes absolute factors.

For either quotient, sum over $A,B,D$ in their respective
intervals, use (3) and apply the fixed-value bound. This gives
$$
             n\le\mathcal B(Y)\,A B_\pm (U/D_\pm+D_\pm).         \tag{4}
$$
For an individual $w_h$ all finite orders are supported on
$APU$. The same count of orders as for $C$, followed by the
individual fixed-value bound, gives
$$
                          n\le\mathcal B(Y)\, A P U .             \tag{5}
$$
Multiply the two bounds (4). By (1) and $1\le U\le H^2$,
$$
 \begin{aligned}
 (U/D_++D_+)(U/D_-+D_-)
  &=U^2/H+H+U(D_+/D_-+D_-/D_+)\\
  &\le 4UH .
 \end{aligned}
$$
Consequently $n^2\le\mathcal B(Y) A^2 P U H^2$. With (5) this
yields
$$
             n^3\le\mathcal B(Y) A^3(PUH)^2
                    \le\mathcal B(Y)\,Y^2/\sqrt R .
$$
Taking cube roots and summing the groups proves the theorem.

## 4. A gain from the free primes

In a group as above put $X=HPU=x/R$. Then
$$
      n\le\mathcal B(Y)\,A
             \left(X^{3/5}+P^{1/2}U\right)
        \le \mathcal B(Y)\,A
             \left(X^{3/5}+X^{2/3}P^{-1/6}\right).               \tag{6}
$$
The second inequality follows from $U\le H^2$.
In particular if $P\ge P_0$ then the overall count is at most
$\mathcal B(Y)(Y^{3/5}+Y^{2/3}P_0^{-1/6})$.

Let $P_\pm$ consist of the primes of $P$ on which $V_\pm$ has
nonzero order, so that
$$
          P_+P_-=P,\qquad B_+=D_-P_+,\quad B_-=D_+P_- .
$$
Include dyadic intervals for $P_\pm$ in the grouping, separating
$U=1$ if necessary. We always have the direct support bounds
$$
                       n\le \mathcal B(Y) A B_\pm U .            \tag{7}
$$
In particular $U=1$ already gives $n^2\le\mathcal B(Y)A^2 X$.
When $U>1$ we also have
$$
                n\le\mathcal B(Y)\,A\, X/(D_+\sqrt{P_+}).        \tag{8}
$$
Indeed consider $V_+w_h^{\pm2}$. On $D_+$ both orders are zero.
At each prime of $P_+$ exactly one of the two choices has order
zero. Thus one choice omits a product at least $\sqrt{P_+}$
of these primes. It is a nonunit, since at a prime of $U$ the
orders being added have magnitudes one and two. The
[second fixed-denominator bound](ratios.md#1-three-types-of-genus-three-curves)
applies since $V_+=w_i/w_j$ and we may invert $w_j$ and $w_h$.
Its proof uses just the seven roots, by the same reconstruction
after [elimination](count.md#1-eliminating-the-unshared-power).
The product of the distinct supporting primes is at most
$A X/(D_+\sqrt{P_+})$, and the absolute orders at each prime
$p$ are at most $4v_p(x)$. Counting possible support products
and using the order count of §2 proves (8).

Compare $D_\pm^2$ to $U$ for one representative of the group.
Interchange the two labels if needed, inverting $w_j$ throughout.

* If both $D_\pm^2\le U$, the two bounds (4) imply
  $n^2\le\mathcal B(Y) A^2 P U^2$ by (1).
* If both $D_\pm^2\ge U$, the same bounds give
  $n^2\le\mathcal B(Y) A^2 P H^2$. Multiply by the two
  bounds (7) and by (5) to obtain
  $n^5\le\mathcal B(Y) A^5 X^3$.
* Suppose $D_+^2\ge U\ge D_-^2$. By (4),
  $$
   n\le\mathcal B(Y) A H P_+,\qquad
   n\le\mathcal B(Y) A D_+P_- U/D_- .
  $$
  The product gives $n^2\le\mathcal B(Y) A^2 X D_+^2/H$.
  Multiplying the first bound by the square of (8) gives
  $n^3\le\mathcal B(Y) A^3 X^2 H/D_+^2$.
  Again $n^5\le\mathcal B(Y) A^5 X^3$.

This proves (6). In particular a sequence of groups with
$n=Y^{2/3-o(1)}$ must satisfy $R,P=Y^{o(1)}$ and
$H_1,H_2,H_3=Y^{1/3+o(1)}$, by (5), (6) and $x\le Y$.
