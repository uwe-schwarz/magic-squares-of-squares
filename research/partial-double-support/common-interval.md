# A further interval when one progression shares both primes

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $x=p^kq^\ell$ with $p,q$ distinct primes be one of the two
largest coefficient corner roots in a primitive magic square of nine
distinct positive squares. Suppose the gcd on one line through $x$
is $G=p^gq^h$, with $g,h>0$.

**Theorem.** Whether this line is a side or the diagonal,
$$
       \boxed{\min(g/k,h/\ell)<1/64,\qquad
              \max(g/k,h/\ell)<1/20.}
$$
Thus one exponent is at least 65 and the other at least 21.
In particular $k+\ell\ge86$.

The [side strips](side-slopes/high.md) and
[diagonal strips](diagonal-strips.md) already give the second
inequality. In particular $\gcd(G,x/G)=G$, so
$G>20\,000$ on [a side](small-support.md) and $G>10^6$ on
[the diagonal](small-diagonal.md). If the first inequality fails,
both slopes $k/g-1,\ell/h-1$ lie in the same interval $[19,63]$.
This permits a single coefficient test for the two primes.

## The twenty cases

Use the variables $z,v$ and the four radicals of the earlier
[side](side-twentieths.md#1-choosing-the-two-parameters) or
[diagonal](diagonal-twentieths.md#1-the-two-local-variables)
calculation. At the two chosen places over $p,q$ the orders
of $(z,v)$ are $(2g,2(k-g))$ and $(2h,2(\ell-h))$. Each radical
has square
$$
        1+z(c_a+b_a v+c_a v^2)+z^2 v^2.
$$
Use the labels D and S for the two rows of the side calculation.
Label the diagonal calculation A. Write $R_J$ for the product of
the radicals with indices in $J$, using the normalized $Z_a$ in
case A. In D and S the signs at $p$ are all positive and those
at $q$ are $\eta=(\eta_1,-\eta_1,\pm1,\pm1)$. In A we may choose
$\eta_1=1$, with all signs still positive at $p$. This gives
$8+8+4$ cases.

Keep only $J$ with $\prod_{a\in J}\eta_a=1$. In A require also
$|J\cap\{1,2,4\}|$ even, so the local square root of $-1$
cancels. Each product then uses the very same series with constant
term one at both primes. Form the rational number
$$
       H=z^{-m}v^{-b}P,\qquad P=\sum C_{Jij}z^iv^j R_J .
$$
The integer coefficients obey the reflection
$$
 C_{J,2m-u-i,2b-u-j}=\epsilon_J C_{Jij},\qquad u=|J|,
$$
with nonnegative indices on both sides. Here $\epsilon_J$ is
$(-1)^{|J\cap\{1,3\}|}$ in D and S and $(-1)^{|J\cap\{1\}|}$
in A. This is precisely conjugation as proved in the
[side reflection](side-twentieths.md#2-rational-laurent-forms)
and [diagonal reflection](diagonal-twentieths.md#2-an-odd-rational-number).
Hence $H$ is rational and integral away from $p,q$. It is nonzero
because the sum of coefficients for $J=\varnothing$ is odd and
every other product vanishes modulo two.

## A common coefficient test

For each case the [coefficient file](common-interval.txt) gives
$m,b,L$ and one representative of each reflected pair. Check that
$$
     [z^iv^j]P=0\quad\text{for}\quad
     0\le i<m+L+\max\{19(b-j),63(b-j)\}.                       \tag{1}
$$
The right side is nonpositive once $j\ge b+\lceil(m+L)/19\rceil$.
For every surviving pair and every $19\le s\le63$ we get
$i-m+s(j-b)\ge L$. Taking $s=k/g-1$ and $s=\ell/h-1$ gives
$H\in G^{2L}\mathbf Z$ by the two orders above. The formal
series converge at these places since both variables have
positive order and the coefficients are integral at odd primes.

For $a=2(i-m)+u$ and $c=2(j-b)+u$ use the real bound
$$
       |H|\le\sum |C_{Jij}|\,4^u
          \left\lceil\sqrt{10^{|a|}T^{|a-c|}}\right\rceil,
       \qquad T=\begin{cases}6&\text{in A},\\10&\text{in D and S}.\end{cases}
$$
This is the [side estimate](side-twentieths.md#4-real-bounds-and-verification)
or the [diagonal estimate](diagonal-twentieths.md#4-the-real-estimate).
Call the sum $B_H$. The largest rounded value in each group is
as follows, using the order $L$ of each individual form.

| Case | Forms | Maximum of $\lceil B_H^{1/(2L)}\rceil$ | Known lower bound for $G$ |
| --- | ---: | ---: | ---: |
| A | 4 | 802780 | 1000000 |
| D | 8 | 15746 | 20000 |
| S | 8 | 15177 | 20000 |

In every case $B_H<G^{2L}$. This contradicts $0<|H|$ and
$G^{2L}\mid H$.

## Verification

Run the [checker](common-interval.py) with standard Python 3.9
or later from the repository root.

~~~sh
python3 -B research/partial-double-support/common-interval.py
~~~

Each block begins with the case, signs at $q$, then $m,b,L$.
The other lines give $J$ as digits (a dash for the empty set),
$i$, and the coefficients starting with $j=0$. Unlisted entries
are zero except for reflections. The checker reconstructs all
terms, checks the two sign restrictions, parity, (1) and the
strict real inequality. It reuses the exact square-root recurrences
in the earlier checkers with $z=4u'$ in A and $z=8u'$ in D and S.
These scalings do not change vanishing. Condition (1) is closed
under decreasing either index, so all truncations are exact.
The construction used weighted lattice reduction in the integer
kernel of (1). Verification uses only integer arithmetic.
