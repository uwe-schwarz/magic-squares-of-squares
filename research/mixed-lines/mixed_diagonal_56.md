# A diagonal fraction below one fifty-sixth for agreement of lines 2 and 3

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [mixed hypotheses](mixed_twelfth.md) at one of the
two largest coefficient corners of a primitive magic grid of
nine distinct positive squares. Suppose $x=p^kq^j$ with two
distinct prime divisors. An incident side and the incident
diagonal have progression gcds $A=p^g>1$ and $B=q^h>1$.
Assume $\theta=1$, the case where the diagonal and the
primitive side agree. The [side-diagonal notation](../side-diagonal/README.md#1-the-three-patterns)
interchanges lines 2 and 3 and writes $\ell$ for $j$.

**Theorem.** Under these hypotheses $j>56h$.

## 1. Removing the pole on the unbounded side

Let $\rho=2k/g-1$ and $\sigma=2j/h-1$. The [individual
bounds](mixed_individual.md) give $\rho,\sigma>39$. Assume
$\sigma\le111$. We have
$$
          A^4<5B/2,\qquad B>2^{39}                             \tag{1}
$$
by the [trace inequality](mixed_twelfth.md#1-signs-and-traces)
and the [diagonal lower bound](../side-diagonal/agreement_23_range.md).
The latter uses the opposite numbering of the primitive side
and the diagonal, leaving their agreeing pair unchanged.

Use the odd Laurent monomials, sign conventions, residue test
and absolute bounds of the [two-change proof](mixed_double_change.md).
The [data](mixed_diagonal_56.json) specify an interval for
$\sigma$, an order $d$, a loss $a$, a residue prime and sparse
rows in the same format as there. Write $C$ for the largest
absolute bound over the rows of an interval.

The [checker](mixed_diagonal_56.py) verifies that over $p$
every term including its reflection has pole indices $l\le1$
and $r\le a$. The full coefficient of $Z^{-1}$ vanishes by
the polynomial test of
[the earlier diagonal proof](mixed_high_diagonal.md#2-removing-the-pole-when-both-signs-change).
That test concerns only the branch at $p$, which has the same
signs and weights $(1,\rho)$ here. The other unit series have
no negative powers. Thus the normalized order is at least
$-a$ independently of $\rho$.

## 2. A change of parameter at the diagonal prime

Use [the two branches](mixed_twelfth.md#3-two-local-branches),
writing $S^2=U_0$ with constant term one and $V_0=Z^2/U_0$.
Replace $Z$ by $TS$. This is an invertible formal substitution
since $T=Z/S$ is $Z$ times a unit of constant term one. It
preserves the lowest weights, using the same weights on $(X,T)$
as on $(X,Z)$. The defining equation of $U_0$ now gives
$$
 D=1-X^2-X^2T^2,\quad H=1+T^2-X^2T^2,\qquad
                  DS^2+6XTS=H .
$$
Thus the program uses
$$
 S=\frac{\sqrt{9X^2T^2+DH}-3XT}{D},\qquad V_0=T^2 .
$$
For the two unit midpoint series $E_0=Ze/S$ and $F_0=f$ on
this branch take the square roots with constant term one of
$$
 \begin{aligned}
 E_0^2&=(S^2+T^2)(1+X^2)+4XTS,\\
 F_0^2&=1-4XTS+X^2T^2S^2-T^2-X^2S^2 .
 \end{aligned}
$$
These are precisely the cited identities with
$(U,V)=(-V_0,-U_0)$. For a term with indices $r,l,n,i,j,c$
and $b=l+i-n$ the variable part therefore becomes
$$
    X^{-r}Z^{-n} S^{-b}(Ze)^i f^j
        = X^{-r}T^{-n}S^{-l} E_0^i F_0^j .
$$
The factors $\iota^b(\sqrt2)^c$ remain separated by parity
as in the [odd-power test](mixed_double_change.md#2-columns-and-poles).
The program receives $-b$ in the third index from
$\texttt{expanded}$, so it recovers $l=n-i-(-b)$.
Only $-1,0,1$ are needed. All unit series have even total degrees,
so the local sign adjustments are unchanged.

For each endpoint $m$ clear $X^uT^v$, using the largest
$r,n$ respectively. Test the resulting series modulo
$s^L$, $L=d+um+v$, at
$$
          X=4w s^m,\qquad T=4s,\qquad
             1\le w\le1+\lfloor(L-1)/m\rfloor .
$$
For each exponent $i<L$ the degree in $w$ is at most
$\lfloor i/m\rfloor$, so these checks prove all required
bivariate cancellations. As $m$ is odd, the program stores
only even powers of $s$ for the unit series. The cleared
monomial offsets retain their full exponents. Linearity
of each surviving monomial weight gives normalized order
at least $d$ throughout the interval.

## 3. Contradiction and reproduction

The residue test modulo five verifies that at least one of the
rational values is nonzero for every choice of signs. Clearing
the denominator and applying (1) gives
$$
         B^d\le C A^a,\qquad
         2^a B^{4d-a}<5^a C^4
              <2^{a+39(4d-a)} .
$$
The last inequality is checked in integers, contradicting (1)
in each interval. This proves the theorem.

Use [mixed_high_diagonal.py](mixed_high_diagonal.py), its
dependencies and the JSON data alongside the checker.
Run with standard Python and assertions enabled.

~~~sh
python3 -B mixed_diagonal_56.py
~~~

Each line gives the endpoints, order, loss, residue prime,
number of vectors and bit length of $C$.

~~~text
closed 39 65 32 3 5 3 416
closed 65 111 29 3 5 2 1068
~~~
