# Bounding the diagonal slope by a simultaneous residue test

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the full nine-root hypotheses of the
[adjusted operator estimate](agreement_23_large.md), with
agreement of the primitive side and the diagonal.

**Theorem.** Under these hypotheses
$$
          \boxed{B>2^{39},\qquad \ell/h<2\cdot10^6,\qquad \ln\ln x<22 .}
$$

## 1. The finite interval

Assume $B<2^{39}$. By the
[diagonal lower bound](agreement-23-product.md)
and [prime diagonal result](agreement_23_power.md),
$$
                 2^{33}<B=q<2^{39},\qquad h=1 .
$$
Here $A=p^g$ satisfies $2A^4<5B$, so $A<1100$. The distinct
primes satisfy $p\equiv\pm1\bmod8$ and $q\equiv1\bmod8$.
Use the orientation of the diagonal lower bound with
$$
     X=w_3/w_2,\qquad S=w_1w_2,\qquad
     X=(c+w\sqrt2)/B .
$$
Invert all three $w_i$ and exchange both chosen places if
needed to have $w>0$. By §3 there,
$$
      c=r^2+2s^2,\quad B=|r^2-2s^2|,\quad w=2rs,
      \qquad B<c<4B,\qquad v_p(w)=2g .
$$
Use positive coprime $r,s$ with $r$ odd. In particular
$2r^2<5\cdot 2^{39}$ and $4s^2<5\cdot2^{39}$.
Exactly one of $r,s$ has $p$-order $2g$ and the other
is a unit there. The [checker](agreement_23_range.cpp)
covers both choices, allowing extra candidates.

## 2. Four exponents modulo 120

Write $\lambda=1+\sqrt2$, $\xi=\lambda^2$.
Use a positive norm-one generator $\pi$ for the side prime,
as in §2 of the diagonal lower bound. Choose the sign
$\delta=\pm1$ so $\pi^\delta$ has order one at the chosen
place above $p$. As $h=1$, the orders of $X$ above $q$
are $\pm1$ and it has no other finite support. The orders
of the three elements $w_i$ and the positive unit group give
$$
 \begin{aligned}
 w_1&=\lambda\,\pi^{\delta(g-k)}X^\ell\xi^a,\\
 w_2&=\lambda\,\pi^{-\delta k}X^{-\ell}\xi^b,\qquad
 w_3=Xw_2 ,
 \end{aligned}                                                    \tag{1}
$$
for integers $a,b$. Indeed dividing by $\lambda$ makes the
norm positive and the indicated powers account for all finite
orders. The checker uses $\delta=1$ and tries both $X$ and
$1/X$. This suffices since simultaneous inversion changes
$\delta$ to $-\delta$, $X$ to $1/X$ and $(a,b)$ to
$(-a-1,-b-1)$, preserving the squared first components.

For each auxiliary prime $t$ in the following table omit its
test if $t=p$. Otherwise all denominators in (1) are units
modulo $t$. Work in
$\mathbf F_t[\sqrt2]$ with the norm-one group modulo signs.
The order $n$ of this group is given below.
$$
 \begin{array}{c|rrrrrrrrr}
   t&59&29&31&19&11&5&17&41&241\\ \hline
   n&30&15&15&10&6&3&8&20&120
 \end{array}
$$
Indeed the norm-one group before quotienting has order
$t-1$ in the split case and $t+1$ in the inert case.
The checker explicitly finds an element $e$ of order $2n$
and identifies $e^i$ and $-e^i$ with the same index modulo $n$.
Let $P,z,u$ be the indices of $\pi,\xi,X$, respectively.
The index of $X$ follows directly from the residues of
$r,s$ by taking $(r+s\sqrt2)^2/(r^2-2s^2)$ up to sign.

Let $W_i$ be the square of the first component of
$\lambda e^i$. For a possible quadruple $(k,\ell,a,b)$ set
$$
    D=P(g-k)+za,\qquad F=-Pk+zb,\qquad
    i=D+\ell u,\quad j=F-\ell u,\quad l=j+u\pmod n .
$$
By (1), $W_i,W_j,W_l$ are the squares of the normalized
opposite endpoint roots at the two sides and diagonal.
Thus the corner and both additional midpoints require
$$
       W_i+W_j=1+W_l,\qquad
       2(W_i+W_l),\ 2(W_j+W_l),\ 2(W_i+W_j)
                   \ \text{are squares modulo }t .
$$
The last square is $2(1+W_l)$, given by the diagonal midpoint.
Zero is allowed. The class $\texttt{Prime}$ enumerates all
triples $i,j,l$ with these properties. For each $\ell\bmod n$
store $u=l-j$ at the key $(\ell,i-\ell u,j+\ell u)$.

The first six group orders divide 30. The class $\texttt{Sieve}$
enumerates all four exponents modulo 30. It retains all possible
tuples of six indices, using the product of the six option
lists for each quadruple. For each retained quadruple lift
all four exponents modulo 120 and use the three remaining
primes. This produces the full set of possible nine indices
as a table of bit masks. When a prime equals $p$, its
coordinate has a single unrestricted value. Every true
solution must occur in this table.

## 3. The final congruence

For a surviving candidate $B$, require
$d^{B-1}\equiv1\bmod B$ for $d=2,3,5,7,11,13,17$.
These tests reject only composites. Every survivor is checked
by the long-precision test of
[§3 of the diagonal lower bound](agreement-23-product.md#3-enumeration-and-precision).
Indeed $(X^2-1)S^2\equiv1\bmod q^{2\ell}$ at the place of
positive $X$-order. Use the least $m$ with $q^m\ge2^{288}$.
Now $m\le9<\ell$ by
[the individual exponent bound](../mixed-lines/mixed_individual.md).
The cap $10^{30}$ on both exponents in
$S=\pi^j\xi^v$ follows from $|v|<|j|+2$,
$|j|=2k-g$ and $\ln\ln x<56$ from the adjusted operator
estimate, since $2e^{56}/\ln7+2<10^{30}$.
There is no exception, proving $B>2^{39}$ by oddness.
By [distinct Taylor pairs](agreement_23_distinct.md)
this forces $\ell/h<2\cdot10^6$.
The two smaller ranges of
[the uniform height proof](agreement_23_large.md#7-a-uniform-height-bound)
now give $\ln\ln x<22$.

## 4. Reproduction

Use C++20 with 64-bit signed longs, unsigned 128-bit
integers for the masks, GMP and assertions enabled.
All residue indices fit in signed 32-bit integers. For
example the first six coordinates give at most 1,215,000
keys, the largest prime table uses $120^3$ keys and
mask shifts are below 120. The parameters $r,s$ are below
$2^{21}$, and their quadratic expressions and the fourth
powers in the side bound fit in signed longs. The large
norm and local calculations use GMP.

~~~sh
g++ -std=c++20 -O3 -fopenmp agreement_23_range.cpp -o check39 -lgmpxx -lgmp
OMP_NUM_THREADS=10 ./check39
~~~

OpenMP is optional. The result lines for individual side
powers may appear in different orders. The last line is

~~~text
powers 91 examined 4649912167 passed 861906 local 152968
~~~

This counts side powers, candidate parameter pairs with
multiplicities, pairs passing the simultaneous residue test
and pairs reaching the final local calculation.
