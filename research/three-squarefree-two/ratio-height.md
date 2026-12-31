# Either few configurations or small ratios at the least corner

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Consider the [seven incident roots](least.md) at the least
corner $x=a\le Y$, labeled $z_2=b<z_1=c<z_3=d$. Put
$$
     w_i=(z_i+\sqrt2 y_i)/x,\qquad V_{ij}=w_i/w_j.
$$
Use the **positive** endpoint signs. Write $V_{ij}=r_{ij}+\sqrt2 s_{ij}$.
We use the naive projective height of the rational point
$$
     Q=[1:r_{12}:s_{12}:r_{13}:s_{13}:r_{23}:s_{23}].
$$
The theorem is a dichotomy. Apart from $O(Y^{3/5}\mathcal B(Y))$
primitive septuples, we have
$$
                  \boxed{H(Q)\ll Y^{9/5}}.                     \tag{1}
$$
Here $\mathcal B(Y)=\exp(O(\log Y/\log\log(3Y)))$. It is
permitted to change its absolute constant throughout.
This saves a power over the common denominator $x^2$ even after
allowing the six real coordinates to grow. With all nine roots
the [graph of this map](../surface-approach/least.md) will
bound the count in the second case.

## 1. Sign products

Use the [pair notation](determinant.md#1-the-supports-of-two-quotients)
$$
 x=RX,\qquad R=\prod_{p^k\parallel x,\ k\ge2}p^k,\qquad
 A=\operatorname{rad}(R),\qquad X=PF,\quad F=H_1H_2H_3.
$$
Here $P$ consists of the simple primes shared with no other
corner, $H_i$ those shared with $z_i$. Put $N_i\mid H_i$
equal to the product where the other two $w$'s have the same
order at a place over the prime. Set
$$
                 N=N_1N_2N_3,\qquad W=d/b .
$$
The maximum absolute value of an affine coordinate of $Q$ is
$O(W)$, since each $w_i$ is comparable with $z_i/x$ and
$\bar V_{ij}=1/V_{ij}$. At a prime of $N_i$ the three orders
are $0,1,1$ up to simultaneous negation and permutation.
Thus every ratio has absolute orders at most one, saving a
factor of this prime in the common denominator. At every
other prime of $x$ twice its multiplicity suffices. Since
$\mathbf Z[\sqrt2]$ is the full ring of integers, we have
$$
                         H(Q)\ll Y^2 W/N .                     \tag{2}
$$

Group by dyadic intervals for the factors above, $W$ and
the products used below. There are only powers of $\log(2Y)$
many groups by the [polynomial height bound](least.md#1-polynomial-size-suffices).
Each estimate on a group of size $n$ can use the parameters of
any representative, up to an absolute factor. Write $\lesssim$
for an inequality up to a factor $\mathcal B(Y)$. Whenever a
case gives $n\lesssim Y^{3/5}$ we may set those groups aside.
In the rest of the proof the surviving groups may be taken
larger than $Y^{3/5}$ times a sufficiently large common
$\mathcal B(Y)$ factor, so inequalities obtained by comparing
with this threshold have absolute implicit constants.

## 2. One quotient is close to one

Choose **any** index $h$, put $H=H_h$, $U=F/H$ and call
the other indices $i,j$ with $j=3$ if $h$ is a side. Use
$V_+=w_i/w_j$, $V_-=w_iw_j$. Set
$$
  D_+=N_h,\qquad D_-=H_h/N_h,\qquad
  B_\pm=D_\mp P_\pm ,
$$
where $P_\pm$ consists of the primes of $P$ with nonzero order
in $V_\pm$, so $P_+P_-=P$. Put $W_+=W$ when $h=2$, and put
$W_+=1$ otherwise. Always set $W_-=1$.

The [pair congruences](determinant.md#2-recovering-a-condition-at-the-omitted-primes)
and the [arbitrary-order extension](least.md) give
$$
 \begin{aligned}
 n&\lesssim A B_\pm \left(D_\pm+\frac{U}{D_\pm W_\pm^2}\right),
                                                               \tag{3}\\
 n&\lesssim A B_\pm U,\qquad n\lesssim A P U,\\
 n&\lesssim A X/(D_\pm\sqrt{P_\pm}) \quad (U>1).
 \end{aligned}
$$
The last two lines are precisely the individual and support
bounds (5), (7), (8) of the pair argument. They do not require
$H$ to be the largest. For the minus label in (8) reverse
$w_j$ first. If $U=1$, the product of the two direct pair
bounds gives $n\lesssim A\sqrt X\le\sqrt Y$.

We justify the new factor in (3). When $h=2$,
$$
           0<1-V_+<1-c/d
             =\frac{b^2-x^2}{d(d+c)}\le W^{-2}.
$$
Indeed $y_1/y_3>c/d$, and $V_+\ge c/d>1/\sqrt2$.
For fixed multiplier $C$ in the [balanced-generator proof](determinant.md#2-recovering-a-condition-at-the-omitted-primes),
write $V_+=C\gamma/\bar\gamma$ with
$\gamma=u+v\sqrt2$ and $|u|,|v|\ll\sqrt U$.
The two absolute values of $\gamma$ are comparable with
$\sqrt U$. Thus $|C|$ is bounded above and below by positive
constants here. The possible values of $\gamma/\bar\gamma$
lie in an interval of length $O(W^{-2})$.
On $|v|\le|u|$ recover $v/u$ from $t=\gamma/\bar\gamma$
as $(t-1)/(\sqrt2(t+1))$, and on the other chart recover
$u/v=\sqrt2(t+1)/(t-1)$. The relevant denominators on
these charts are bounded away from zero since
$t+1=2u/\bar\gamma$ and $t-1=2\sqrt2 v/\bar\gamma$.
Splitting by denominator sign if needed, the slopes lie in
intervals of total length $O(W^{-2})$. Their spacing is
$\gg D_+^2/U$. This gives $O(1+U/(D_+^2W^2))$ choices
before summing over the same $A,B_+,D_+$ as before.

## 3. What a large group forces

Suppose for at least one label $D_\pm W_\pm\ge\sqrt U$.
If this holds for both, (3) gives $n\lesssim A H P_\pm$
for each. Multiply these bounds, both direct pair bounds
and the individual bound to get $n^5\lesssim A^5 X^3$.
Otherwise name the qualifying label $s$ and the other $t$.
Then
$$
 n\lesssim A H P_s,\qquad
 n\lesssim A D_s P_t U/D_t,\qquad
 n\lesssim A X/(D_s\sqrt{P_s}).
$$
The product of the first two gives
$n^2\lesssim A^2 X D_s^2/H$, and the first times the
square of the third gives $n^3\lesssim A^3 X^2 H/D_s^2$.
Again $n\lesssim A X^{3/5}\le Y^{3/5}$.

We can therefore suppose both labels fall below their thresholds
for every $h$. Multiplying (3) for the two signs gives
$$
             n^2\lesssim A^2 P U^2/W_+^2
                  \le Y F/(H_h^2W_+^2).
$$
Consequently in the remaining groups
$$
       F/H_h^2\gg Y^{1/5}\quad(h=1,2,3),\qquad
       W^2\ll F/(H_2^2 Y^{1/5}).                               \tag{4}
$$
Taking a largest $H_h$ in the first inequality shows that the
smallest $H_i$ is $\gg Y^{1/5}$. In particular $F\gg Y^{3/5}$
and $W^2\ll F/Y^{3/5}$.

## 4. Keeping the positive orientation

The [fourth-power argument](five-eighths.md#2-fixing-all-but-a-fourth-power)
for **these** signs gives
$$
                     n\lesssim A P (N+K),\qquad K=H_3/N_3.
$$
Here $N$ is exactly the support in $F$ of $w_1w_2w_3$.
The argument counts $O(1+K/N)$ directions before multiplying
by $APN$. The earlier choice $N\le\sqrt F$ was used only
to simplify the final bound. The [least-corner adjustment](least.md#2-the-exceptional-product-and-the-fourth-power)
applies unchanged.

But $A P K\le x/(H_1 H_2)\ll Y^{3/5}$ by (4). Thus a surviving
group requires $N\gg Y^{3/5}/(AP)\ge F/Y^{2/5}$. This gives
$$
          \frac{N}{W}\gg \frac{\sqrt F}{Y^{1/10}}
                         \gg Y^{1/5}.
$$
Now (2) proves (1). Summing the discarded groups costs at most
$Y^{3/5}\mathcal B(Y)$.
