# Two partial sides with two sign changes and a bounded smaller slope

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Take seven distinct positive integers satisfying
$$
 x^2+z_i^2=2y_i^2\quad(1\le i\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
Let
$$
 x=p^kq^\ell,\quad A=(x,z_1)=p^g,\quad B=(x,z_2)=q^h,\qquad
 \rho=2k/g-1,\quad\sigma=2\ell/h-1,
$$
where $p,q$ are distinct primes, $0<g<k$ and $0<h<\ell$.
In the two-change orientation specified below,
$$
             \min(\rho,\sigma)\le68\quad\Longrightarrow\quad AB<2^{28}.
$$
This contradicts the [lower bound](two-change-product.md), so both
slopes exceed 68. The larger slope is unrestricted.
The two remaining midpoint equations
of a nine-square grid do not enter.

Run `python3 -B two_changes_check.py` in this directory. The checker
uses the Python standard library and three sets of integer vectors
in `two_changes_low.json`, `two_changes_range.json` and
`two_changes_strips.json`. Its three helper modules verify the
identities, bounds and nonvanishing tests below in exact arithmetic.
No lattice computation is required for verification.

## 1. Coordinates

The two partial gcds imply $x$ is odd, since an even $x$ would force
both neighbors even. All seven entries are odd. At $p$, the orders of
$z_1,z_2,z_3$ are $g,0,0$ and those of the corresponding midpoints
agree. The analogous assertions hold at $q$. The midpoint equations
show that two is a square modulo both primes, hence both split in
$K=\mathbf Q(\sqrt2)$ and are at least seven.

For suitable endpoint signs put
$$
 w_i=(\pm z_i+\sqrt2 y_i)/x,\qquad X=w_1/w_2,\qquad
 u=1/(w_1w_3),\qquad v=w_2/w_3.
$$
The two-change case has orders of the $w_i$ at chosen places over
$p,q$ equal to $(-k+g,-k,-k)$ and $(\ell,\ell-h,-\ell)$,
respectively. This is the two-change convention in the seven-root
argument. Conjugation takes $w_i$ to $-1/w_i$ and $X,u,v$ to
their inverses. The latter have orders
$$
 \begin{array}{c|ccc}
       & X & u & v\\ \hline
 p\text{, divided by }g & 1 & \rho & 0\\
 q\text{, divided by }h & 1 & 0 & \sigma
 \end{array}
$$
and opposite orders at the conjugate places. There is no other
finite support. We may assume $\rho\le\sigma$. If necessary replace
$(w_1,w_2,w_3)$ by $(1/w_2,1/w_1,w_3)$ and exchange the primes and
gcds. This fixes $X$ and interchanges $u,v$.

Direct substitution gives
$$
 C(u^2+v^2)=1+6Xuv+X^2u^2v^2,\qquad C=1+X^2,\qquad Xuv=w_3^{-2}.
 \tag{1}
$$
In particular $v\equiv\pm1$ at the chosen place over $p$ and
$u\equiv\pm1$ over $q$. We may multiply $w_1,w_2$ independently
by signs, preserving (1), to obtain the branch with constant term
one at both places. All bounds below use absolute values.

At either real embedding $|w_i|^{\pm1}<3.147$ and
$|w_3|^{\pm1}<2.415$, by $z_i<\sqrt2 x$ and $z_3<x$.
Moreover $2y_1 y_2<2x^2$ and $z_1z_2<x^2$ by the corner identity.
Hence $|X+X^{-1}|<6$ and
$$
 |X|^{\pm1}<T=5.83,\qquad |u|^{\pm1},|v|^{\pm1}<8.
$$

All auxiliary values $F$ will satisfy $\bar F=\tau F$ for a sign
$\tau$, be integral away from $p,q$ and have normalized orders at
least $e>0$ at the chosen places. It follows that
$F/(AB)^e$ is integral. If $F\ne0$, taking the norm gives
$$
                       (AB)^e\le |F|.
 \tag{2}
$$
The certificates bound $|F|<2^{28e}$.

We can assume $\sigma\ge4$. To see this, write $N=q^{2\ell-h}=B^\sigma$
and $Nv=c+t\sqrt2$ with integral $c,t$. The numerator is a unit at
one place above $q$, so $q\nmid c$. By (1),
$C(v^2-1)=6Xuv+X^2u^2v^2-Cu^2-X^2$. The unique lowest order term
at $p$ on the right is $-X^2$ since $\rho>1$. Thus
$2\sqrt2 t=N(v-v^{-1})$ has order $2g$. Since
$(c+N)(c-N)=2t^2$, one nonzero factor is divisible by $A^4$.
Both factors are even, and
$|c|/N=|v+v^{-1}|/2\le(y_2\cdot2y_3+z_2z_3)/x^2<\sqrt6+\sqrt2$.
Hence $A^4<(5/2)B^\sigma$. Interchanging sides gives
$B^4<(5/2)A^\rho$. If $\rho\le\sigma<4$, multiplying yields
$A^{4-\rho}B^{4-\sigma}<25/4$, although each factor is a positive
power of a prime at least seven.

## 2. Strips and the lower range

Let
$$
 W=w_1^2+w_2^2-w_3^{-2}-3
   =\frac{(C-X^2u^2)v}{Xu}-3 .
$$
The corner identity gives $\bar W=-W$, so $|W|<9$ by
$W>-3-w_3^{-2}>-9$ at both embeddings. Introduce the series
$$
 D(X,s)=\sqrt{C+(6X^2-1-X^4)s^2+X^2 C s^4},\qquad D(0,0)=1.
$$
The quadratic equation (1) gives at $p$ and $q$, respectively,
$$
 W=\frac{D(X,u)}{Xu},\qquad
 u=\frac{D(X,v)+3Xv}{C-X^2v^2},\quad
 W=-3+(C/u-X^2u)v/X.
 \tag{3}
$$
All power series before the indicated monomial divisions have dyadic
coefficients and converge in the indicated local fields.

For a strip use an integral linear combination of
$$
 X^i u^j W^b + \tau(-1)^b X^{-i}u^{-j}W^b,\qquad
 b\in\{0,1\},\quad |i|+b\le d,\quad |j|+b\le n.
$$
For $(i,j)=(0,0)$ use just the first term and require
$\tau=(-1)^b$. The checker expands each row into individual monomials
and bounds each by
$$
                 9^b(3.147)^{|i-j|+|i|}(2.415)^{|j|}.
$$
The data use a sign and a list of quadruples $(i,j,b,\text{coefficient})$.

At $p$, the series $X^d u^n F$ is regular by (3). For a proposed
slope interval $[a,b_0]$ we check coefficientwise vanishing below
weight $d+n r+e$ with $X,u$ of weights $1,r$ at both endpoints
$r=a,b_0$. Every monomial then has sufficient order throughout the
interval by linearity. For an integer endpoint the checker substitutes
$X=2t,u=2z t^r$. The coefficient of $t^m$ is a polynomial in $z$
of degree at most $\lfloor m/r\rfloor$. Testing more distinct integers
than this degree proves coefficientwise vanishing because each power
of $z$ at fixed $m$ comes from a single monomial. The factors two allow
integer arithmetic.

At $q$, equation (3) gives
$$
 u=C^{-1/2}+O(v^2)+O(Xv),\qquad W=-3+O(v/X).
$$
Thus for $\sigma\ge d+e$ the errors in $F$ have normalized order at
least $e$, using $i\ge-d+b$. For the main terms the checker verifies
$$
                X^d F(X,C^{-1/2},-3)\equiv0\pmod {X^{d+e}}.
$$
Nonvanishing for these strips is checked modulo three. In
$\mathbf F_9=\mathbf F_3[\sqrt2]$ each $w_i$ is an odd power of
$1+\sqrt2$ since its norm is $-1$. The checker considers all $4^3$
choices, including any sign adjustments, giving 28 triples
$(X,u,W)$. For every triple at least one certified row is nonzero.

### Lower range with $1<\rho\le5$

Here we test $\sigma\ge4$ directly using both series in (3).
At $q$, put $X=2t,v=2zt^4$ and check $X^d F$ through degree
$d+e-1$. This is a regular series in $X,v$ since $i+d\ge b$.
At degree $m$ the coefficient has degree at most $\lfloor m/4\rfloor$
in $z$. The same interpolation argument works for every $\sigma\ge4$.

At $p$ the file stores doubled endpoints $k=2r$. Substitute
$X=2t^2,u=2zt^k$ and verify vanishing in $X^d u^n F$ below degree
$L=2(d+e)+kn$. Interpolate the coefficient of degree $L$ as
a polynomial $H(z)$ of degree at most $\lfloor L/k\rfloor$.
The coefficient of $z^n$ is $2^{d+e+n}$ times the coefficient of
$X^e u^0$ in $F$. For each interval the gcd of these integer
coefficients over the available rows has no prime divisor above five.
In the open interval only this monomial can attain order $e$, since
all monomials satisfy the inequalities at both endpoints. Hence at
least one row has order exactly $e$.

The open intervals are $(1,2),(2,3),(5/2,7/2),(3,4),(7/2,9/2)$,
$(4,5),(9/2,11/2)$. The only missing slope in $(1,5]$ is two.
At $\rho=2$, the degree-$L$ terms are, after dividing by
$(X/2)^{L/2}$, precisely $H(2u/X^2)$. Here $2u/X^2$ is a unit.
The four endpoint polynomials from the first two intervals cannot
have a common nonzero root modulo $p$. After removal of monomial
factors the gcd of their six pairwise resultants is $2^{82}$.
The checker computes the integer Sylvester determinants by exact
elimination. Thus a leading term survives at this slope also.

## 3. Squares of slopes

To cover the remaining part below the strips we use a common series
at both places. Set $Z=uv$ and $Y=u+v$. Then
$$
 \bar Y=Y/Z,\qquad CY^2=1+2(1+3X+X^2)Z+X^2 Z^2.
$$
At both places the branch for $Y$ has constant term one and the
normalized weights of $X,Z$ are $1,\lambda$ with
$\lambda=\rho,\sigma$, respectively.

For an integer polynomial of degree at most $2d$ put
$P^*=X^{2d}P(1/X)$. Take
$$
 F=X^{-d}Z^{-1}\big[(P+\tau ZP^*)Y-Q-ZS-\tau Z^2Q^*\big],
                  \qquad S^*=\tau S .
$$
This has $\bar F=\tau F$. A data row stores $\tau$, then
the full coefficients of $P,Q$ in increasing order and the
coefficients of $S$ below degree $d$, also including degree $d$
when $\tau=1$.

For a square $[l,h_0]^2$ verify that the coefficient of $X^i Z^j$
in the bracket vanishes whenever
$$
 i<d+e+(1-j)\begin{cases}h_0&j=0,\\l&j\ge1.\end{cases}
$$
These are exactly the terms whose order could be too small at either
place. The checker computes the root coefficients by squaring and
uses the binomial series for $C^{-1/2}$. The real bound is
$$
 |F|\le\sum_{i=0}^{2d}\left(
     32|P_i|T^{|i-d|}+12|Q_i|T^{|i+1-d|}+|S_i|T^{|i-d|}
                    \right)
$$
by $|Y|,|\bar Y|<16$, $Z^{-1}=X w_3^2$ and
$|w_3|^{\pm2}<6$. The same residue test at three now gives
20 triples $(X,Z,Y)$, each with a surviving row.

## 4. Coverage

The consecutive strip endpoints through 50 are
$$
       5,6,7,8,9,11,13,15,17,20,23,26,30,36,42,50.
$$
The additional strip $[49,58]$ overlaps the previous one on
$[49,50]$. The next strip covers $[58,68]$ and its matching square
reaches 145, overlapping the strip threshold 144.
For each pair of strip endpoints $a,b_0$ the strip covers
$\rho\in[a,b_0]$, $\sigma\ge d+e$. Its matched square starts at
$a$ and reaches at least $\max(b_0,d+e)$. As $\rho\le\sigma$,
these regions cover every remaining pair. The checker verifies this
matching, the low intervals and every bound in (2).
