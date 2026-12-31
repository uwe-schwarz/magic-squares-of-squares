# Counting seven roots with a prescribed product denominator

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Take primitive positive septuples as in the [least-root count](least.md),
with pairwise distinct $x,z_1,z_2,z_3$ in **any** order,
$$
       x\le Y,\qquad 2y_i^2=x^2+z_i^2,\qquad
                         z_1^2+z_2^2=x^2+z_3^2 .
$$
For any choice of signs let
$$
        w_i=(\pm z_i+\sqrt2 y_i)/x,\qquad h=w_1w_2w_3 .
$$
Let $L$ be the least positive integer with $Lh\in\mathbf Z[\sqrt2]$.
Write $\mathcal B(Y)=\exp(O(\log Y/\log\log(3Y)))$ for $Y\ge3$.

**Theorem.** For each prescribed integer $L\ge1$, the number of
septuples realizing this denominator in at least one orientation is
$$
        \boxed{\displaystyle
          \le \mathcal B(Y)\left(1+\frac{Y^{1/3}}{L^{7/9}}\right).}       \tag{1}
$$
In particular a prescribed $L\ge Y^{3/7}$ gives just $\mathcal B(Y)$
possibilities, even allowing arbitrary multiplicities and partial
sharing. Summing (1) gives at most
$\mathcal B(Y)(Z+Y^{1/3}Z^{2/9})$ septuples with some $L\le Z$,
for every $Z\ge1$.

The [genus-two model](triple.md) fixes the value of $h$. Here we
keep a height parameter but need no estimate for ranks. We use
each of the three pair products in turn. Two of them require a
split fourth-power calculation in place of the
[imaginary quadratic one](five-eighths.md).

## 1. Which prime powers disappear from the product?

Every root is odd. An odd prime dividing $x$ divides at most
one of the $z_i$, by the corner identity and primitivity.
For $p^e\parallel x$, at least two of the progressions are thus
primitive at $p$. They show that 2 is a square modulo $p$, so
$p$ splits in $\mathbf Q(\sqrt2)$. At one of the two primes above
$p$ let $t_i$ be the order of $w_i$. At the other the orders are
$-t_i$, by norm $-1$. We have
$$
           |t_i|=e-\min(e,v_p(z_i)),\qquad
           v_p(L)=|t_1+t_2+t_3|.
$$
Indeed after dividing the progression by the common power of $p$,
if the new $x$ is a multiple of $p$ the two conjugate numerators
cannot both vanish modulo the chosen prime. Their product is minus
the square of the new $x$. Otherwise both are units. Outside $x$
every $w_i$ is a unit. In particular $L\mid x^3$.

At $p\mid x$ with $p\nmid L$, two orders have absolute value $e$.
They must be opposite and the remaining one must vanish. For
$k=1,2,3$ let $K_k$ be the product of the **entire** $p^e$ for such
primes with $t_k=0$. Let $X_0$ be the part of $x$ supported on $L$.
Then
$$
         K_1K_2K_3=x/X_0,\qquad X_0\ge L^{1/3}.                 \tag{2}
$$
For each omitted index $k$ take the other two indices $i,j$ and
write
$$
       S_k=w_iw_j=(a_k+b_k\sqrt2)/D_k
$$
in lowest terms with $D_k>0$. Let $M_k$ be the part of $D_k$
supported on $L$, including full exponents. For each $p\mid L$,
$$
   \sum_k v_p(M_k)=|t_1+t_2|+|t_1+t_3|+|t_2+t_3|
                     \ge 2v_p(L).
$$
Consequently
$$
      \boxed{\displaystyle
       \min_k \frac{K_k}{M_k}
          \le\left(\frac{Y}{L^{7/3}}\right)^{1/3}.}              \tag{3}
$$

We may fix all $M_k$ at a cost of $\mathcal B(Y)$ since each is
bounded by $Y^2$ and supported on $L\le Y^3$. We use throughout
the [elementary exponent count](universal.md#1-counting-with-a-small-radical)
for fixed prime support and the usual divisor bound for integers
of polynomial size in $Y$. Also fix $h$. For fixed $L$ its
orders have at most $2^{\omega(L)}$ choices. Each gives
$O(\log(2Y))$ possible unit translates, since both $w_i$ and
$w_i^{-1}$ have [polynomial real size](least.md#1-polynomial-size-suffices).
These factors are absorbed in $\mathcal B(Y)$.

## 2. Extracting a square at each omitted index

Fix an index $k$ attaining (3), and suppress its subscript in
$K,M,S,a,b,D$. Write $V=w_i/w_j$ and put $\epsilon=1$ if $k=3$.
Otherwise choose $i$ on the side and $j=3$, and put $\epsilon=-1$.
We have
$$
 a^2-2b^2=D^2,\quad a>0,\quad b\ne0,\quad (a,D)=(b,D)=1 .
$$
Indeed $D\mid x^2$ is odd, and $S=1$ would give $z_i=z_j$.
All coordinates have polynomial size in $Y$. The
[corner identities](separate.md#2-one-coordinate-divides-the-fixed-integer)
give
$$
\begin{aligned}
 (S+\epsilon/S)(V+\epsilon/V)&=6+\epsilon(w_k^2+w_k^{-2}),\\
 E=L^2(6-h^2-h^{-2})
   &=L^2(S+\epsilon/S)(V+\epsilon/V-h^2/S-\epsilon S/h^2).
\end{aligned}                                                     \tag{4}
$$
Here $E$ is a nonzero integer of polynomial size, by the
[exceptional-product argument](least.md#2-the-exceptional-product-and-the-fourth-power).

Take $c=a$ for $\epsilon=1$ and $c=b$ otherwise. At
$p^e\parallel K$, the elements $S,w_k,h$ are units and $V$ has
absolute order $2e$. The first identity in (4) gives $p^{2e}\mid c$.
In the second, the last factor has order at least $-2e$.
Thus $v_p(c)-2e\le v_p(E)$. At primes of $x$ outside $KL$ one
of $w_i,w_j$ has order zero and the other has absolute order $e$,
so $p\mid D$ and $p\nmid c$. Away from $x$ the last factor in
(4) is integral and $S+\epsilon/S$ is $2a/D$ or $2\sqrt2 b/D$,
so every such prime power of $c$ divides $E$.
It follows that
$$
             c=f K^2,\qquad f\ne0,\qquad (f,M)=1,              \tag{5}
$$
with at most $\mathcal B(Y)$ choices of $f$. Its part away from
$L$ divides $E$, and the part on $L$ uses the same exponent count
as above. In particular we can fix $f$ **before** choosing $K$.

## 3. Fourth powers in two rings

For $k=3$ factor
$$
              D+b\sqrt{-2}=\alpha(s+t\sqrt{-2})^4,\qquad
              N(\alpha)=f^2,\quad s^2+2t^2=K .
$$
This follows from the norm $a^2=f^2K^4$ and coprimality of the
conjugate factors in the norm Euclidean ring $\mathbf Z[\sqrt{-2}]$.
Each prime power of $K$ can be taken from just one conjugate
prime. This also proves $(s,t)=1$ for nonsquarefree $K$.
There are $\mathcal B(Y)$ choices for $\alpha$ by factoring $f^2$.
We have the congruence
$$
         \operatorname{Tr}(\alpha(s+t\sqrt{-2})^4)\equiv0\pmod M.
$$

For $k=1,2$ use $(a-D)(a+D)=2b^2=2f^2K^4$.
The two positive factors have gcd dividing 2. Thus, since $K$
is odd, we can write
$$
        a-D=\alpha s^4,\qquad a+D=\beta t^4,\qquad
        st=K,\quad (s,t)=1,\qquad \alpha\beta=2f^2 ,
$$
with all factors positive. The choices of $\alpha,\beta$ again
cost $\mathcal B(Y)$ and now
$$
                  \alpha s^4-\beta t^4\equiv0\pmod M .
$$

At every odd $p\mid M$ the respective binary quartic has only
simple projective zeros over the algebraic closure. Indeed it
is a sum of fourth powers of two independent linear forms with
nonzero coefficients, since $p\nmid 2f$. Each zero modulo $p$
lifts uniquely in its affine chart modulo any $p^u$. Therefore
the primitive pairs $(s,t)$ have at most $4^{\omega(M)}$ possible
projective classes modulo $M$, including prime powers.

## 4. Spacing and reconstruction

Group $K$ in dyadic intervals $[K_0,2K_0)$. In the imaginary
quadratic case both coordinates have absolute value at most
$\sqrt{2K_0}$. In the split case group $s$ in $[U,2U)$ as well,
so $t\le 2K_0/U$. In both cases the pairs lie in a box
$|s|\le B_1,\ |t|\le B_2$ with $B_1B_2\ll K_0$. All groupings
cost at most powers of $\log(2Y)$.

For one projective class modulo $M$, distinct rational directions
have nonzero determinant divisible by $M$. Rescale the two
coordinates by $B_1,B_2$ respectively. In the chart where the
first rescaled coordinate is larger in absolute value the slopes
lie in $[-1,1]$ and differ by at least $M/(B_1B_2)$. Use the
reciprocal chart for the rest. Thus there are $O(1+K_0/M)$
directions, with at most two primitive pairs per direction.

Each pair recovers $K,a,b,D$, using (5) for the sign of $b$
in the split case. Hence $w_k=h/S$, and the first equation of
(4) determines $V+\epsilon/V$ since $S+\epsilon/S\ne0$.
There are at most two choices of $V$, and positivity fixes $w_i,w_j$
from $S,V$. The three ratios $(w_i-w_i^{-1})/2=\pm z_i/x$
determine the septuple by positivity and primitivity. Applying
(3) to each nonempty group proves (1).
