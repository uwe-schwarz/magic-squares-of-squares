# Extending the mixed side bound by retaining unequal orders

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Take the [mixed hypotheses](mixed_twelfth.md) on one of the two
largest coefficient corner roots $x=p^kq^j$. In the order used
here the gcds with the other corners are $A=p^g$ on a side,
$B=q^h$ on the diagonal and 1 on the other side.

**Theorem.** For a primitive grid of nine distinct positive squares,
$$
                       \boxed{k>21g,\qquad j>20h.}
$$
In particular $k+j\ge43$. The proof allows $j/h$ to be
arbitrarily large.

## Keeping the full order on the diagonal

Write $\rho=2k/g-1$ and $\sigma=2j/h-1$. Both exceed 39 by
[the individual bounds](mixed_individual.md). Agreement of the
two sides is [impossible](../side-diagonal/agreement-12.md).
Agreement of the primitive side and the diagonal already gives
[$k>175g$](../side-diagonal/). Thus only $\theta=0$ in the
[order table](mixed_twelfth.md#1-signs-and-traces) remains.

Suppose $39<\rho\le41$. Reuse the three rows for $\theta=0$
from [Christian's side estimate](mixed_side_tail.md) and its
[coefficient file](mixed_side_tail.json). At least one row gives
a nonzero rational number $F$ by the check at 5. It is integral
away from $p,q$, and the largest real bound $C$ for the three
rows satisfies $C<2^{279}$.

At $q$ the entire coefficient of $Z^{-1}$ vanishes and no
higher pole occurs. Hence every surviving Laurent monomial has
nonnegative $Z$-exponent there. The order at least 18 at weight
$(1,39)$ stays at least 18 at $(1,\sigma)$.

At $p$ the order is also at least 18 at weight $(1,39)$. The
[local monomials](mixed_double_change.md#2-columns-and-poles)
have the form $X^{-r}Z^{-l}$ times a power series with no
negative exponents, with $l\le3$ including all reflections.
Thus each surviving term has weight at least
$18-3(\rho-39)\ge12$. The orders of $F$ at $p,q$ are therefore
at least $12g,18h$, respectively. In particular
$$
                 A^{12}B^{18}\le |F|\le C .
$$
Keeping the extra six powers of $B$ gives
$$
 \begin{aligned}
 A&\le\lfloor(C/17^{18})^{1/12}\rfloor=137427,\\
 B&\le\lfloor(C/7^{12})^{1/18}\rfloor=12371,\\
 AB&\le\lfloor(C/17^6)^{1/12}\rfloor=2336269 .
 \end{aligned}
$$
Here $p\ge7$ and $q\ge17$.

## Checking the remaining trace divisibilities

Use the [same two trace conditions](mixed_twelfth.md#1-signs-and-traces)
and the [norm inequality](mixed_side.md#1-the-norm-on-the-diagonal)
$$
              B^{38}q^2\le q^{2j-2h}<64p^{4k}.
$$
The [verifier](mixed_twenty_one.py) rechecks the three original
forms, their pole indices and real costs. It then calls the
[finite check](mixed_high_diagonal.py) for the three bounds above
and $20g\le k\le21g$, including the lower endpoint for convenience.
It tests $B^2\mid u'$ for the side trace of denominator $p^{2k-g}$
and, on survivors, $A^2\mid v$ for the diagonal ratio of denominator
$q^{2j-h}$. The second step begins at $j=20h+1$ and stops exactly
when the norm inequality fails. The
[unit normalization](mixed_twelfth.md#6-certificates-and-finite-checks)
covers either orientation.

With standard Python 3.9 or later and assertions enabled, run

~~~sh
python3 -B research/mixed-lines/mixed_twenty_one.py
~~~

The last two lines give

~~~text
Side, diagonal, product bounds 137427 12371 2336269
finite 1 0 39 41 81087 213 0
~~~

Among the 81,087 tuples $(p,g,q,h,k)$ entering the first trace
test, 213 pass it. None admits a second trace for any allowed
$j$. This proves the claim.
