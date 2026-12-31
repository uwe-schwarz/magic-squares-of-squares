# Two partial sides with smaller slope between 68 and 83

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the seven-root assumptions, signs and notation of the
[bounded-slope argument](two-changes-range.md). Order the slopes
as $\rho\le\sigma$, exchanging the two sides if necessary.

**Claim.** For $j=0,1,2,3$ we have
$$
      68\le\rho\le(163+j)/2\quad\Longrightarrow\quad AB<2^{28+j}.
$$
The first row contradicts the [product test](two-change-product.md).
The last row gives $AB<2^{31}$ through 83. There is no upper
restriction on $\sigma$. Write $a=\log_2 A$ and $H=\log_2(AB)$.

Run `python3 -B eighty_strip.py` in this directory. The
[checker](eighty_strip.py) reads a [square and a strip](eighty_strip.json)
in the formats of §§2–3 of the bounded-slope argument.
For each family the residue test guarantees a nonzero row $F$.
The norm estimate applies with any common lower bound for the
two normalized orders.

* For $\sigma\le173$ use the square $[68,173]^2$. The three rows
  have $d=116$, normalized orders at least 23, and real bound
  $|F|<2^{570}$. Thus $(AB)^{23}<2^{570}<2^{26\cdot23}$.
* For $\sigma\ge167$ use the four strip rows with $d=129$,
  $n=3$ and $e=38$. The test over $q$ applies since $d+e=167$.
  The two endpoint tests over $p$ give order at least 38 from
  68 through 80. For each monomial $X^iu^jW^m$ put
  $s=\min(|i|,|j|)$ if $ij>0$ and zero otherwise. The real bound
  $(5.83)^{|i|-s}8^{|j|}9^m$ follows by pairing $s$ powers
  using $Xu=1/(w_2w_3)$ and $|Xu|^{\pm1}<8$.
  Summing with absolute coefficients gives $|F|<2^{947}$
  in every row.

To extend the strip beyond 80, recall that $X^du^nF$ is a
regular series in $X,u$ at $p$. Every term of $F$ has exponent
of $u$ at least $-3$. Hence increasing the weight of $u$ from
80 to $\rho$ loses at most $3(\rho-80)$ orders. Up to 81 the
common order is at least 35 and $947<28\cdot35$.
The two tests overlap for $167\le\sigma\le173$.

## Unequal orders above 81

For $81\le\rho\le83$ the normalized order at $q$ is still at
least 38. Taking norms of the nonzero strip value gives
$$
                947>38H-3(\rho-80)a .
$$
Apply the [discriminant triple](unbounded.md#2-a-discriminant-with-a-second-order-error)
with parameters $(27,0),(27,1),(28,0)$. Its three values cannot
all vanish. Their normalized orders are at least
$\min(\rho-57,107-\rho)\ge24$ over $p$ and at least $-57$ over $q$.
This uses only the orders of the two-change orientation.

For each pair $(d,b)$ take the positive scale $D$ making the
coefficients of $DP,Dq$ jointly primitive integers. The local
estimates hold unchanged since the scaled polynomials are integral
and their formal cancellations are unchanged. The checker uses
[formula (1)](../paired-pade/polynomials.md#1-the-missing-block)
for $P$ and truncates $P(s)/\sqrt{1+s}$ to obtain $q$.
Since $|X+1/X|<6$, the [real estimate](numerical.md#1-the-discriminant-triple)
for each scaled value is bounded by
$$
               416D\sum_{i=0}^d R_i36^i < 2^{295},
$$
where the last comparison is exact. Taking the norm of a nonzero
value gives $24a-57(H-a)<295$. Therefore if $H\ge H_0=28+j$
and $r=(163+j)/2$ with $\rho\le r$, then
$$
  38H-3(\rho-80)a
     \ge 38H_0-3(r-80)(57H_0+295)/81>947 .
$$
The affine lower bound increases with $H$ and its smallest
endpoint value over the four cases is $8540/9$. This proves the claim.
