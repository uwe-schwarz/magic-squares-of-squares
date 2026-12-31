# Both partial sides in the two-change case

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [seven-root hypotheses](README.md) with $x=p^kq^\ell$
and two strictly partial side gcds $A=p^g>B=q^h$.
By the [one-change exclusion](one-change.md), the two sides
agree with each other and disagree with the diagonal.

**Theorem.** With $\rho=2k/g-1$ and $\sigma=2\ell/h-1$ we have
$$
          \boxed{2^{31}<AB<2^{78},\qquad 73<\min(\rho,\sigma)<825.}
$$
We also have $\max(\rho,\sigma)<4100$ and $x<10^{6800}$.
The existence of solutions inside these bounds remains open.

## 1. Order of the arguments

First the [original product test](two-change-product.md)
excludes $AB<2^{28}$ without any extra slope assumption.
Next [the square and strip certificates](two-changes-range.md)
give $AB<2^{28}$ if the smaller slope is at most 68. Thus both
slopes exceed 68. We now extend the product test using this
conclusion. The [sharper four-target argument](reversed-threshold.md)
gives $AB<2^{30}$ if both slopes are at least 32768, contradicting
the extended product test. The [alternating determinant](alternating-steps.md)
strengthens this last step to 825 and gives the intermediate bounds
used in §4. It does not depend on the 32768 estimate. Finally the
[weighted certificates](weighted-overlap.md) cover the lower slopes
more efficiently and give $H<78$ and $\min(\rho,\sigma)>73$,
where $H=\log_2(AB)$.

## 2. Three more intervals

Write $D=AB$. For $2^{28}<D<2^{31}$ keep the four ratios per
pair of powers, the local relation (1), the linear congruence (4)
and the distance test (5) of the original product proof.
We can dispense with the short-exponent loop. Indeed $A>2^{14}$
and
$$
          p^{31g-1}\ge A^{30}>2^{420},\qquad
                   2k=(1+\rho)g>69g.
$$
With $m$ the least integer such that $p^m\ge2^{232}$ or
$p^m\ge2^{288}$, this gives $m+1\le31g<2k$ in either case.
The bound $10^{30}$ on both exponents in (4) applies unchanged,
since it follows from the [height bound](weighted-height.md)
independently of $D$.

The [same verifier](two_change_product.cpp) accepts an upper
bit limit $b$ as an argument and then handles
$2^{b-1}\le D<2^b$. It starts at the lower precision and
repeats every inconclusive test at the higher precision.
If either precision excludes the relation, the trace is
impossible. No equality at a power of two is possible since
$D$ is odd.

For $b\le31$ the sieve cutoff is less than $2^{31}/7$.
Products of two candidate powers before the cutoff test are
therefore below $2^{62}$. The preliminary generator norm check
uses coordinates below three times the sieve cutoff and also
fits in a signed 64-bit long. The ratio adjustments have absolute
coordinates below $2^{12}D$ as before. The norm of the resulting
ratio is checked using GMP.

## 3. Reproduction

Compile as in [the original proof](two-change-product.md#4-reproduction).
The invocation without arguments still covers the full range
below $2^{28}$. Run the three further intervals separately.

~~~sh
OMP_NUM_THREADS=8 ./two_change_product 29
OMP_NUM_THREADS=8 ./two_change_product 30
OMP_NUM_THREADS=8 ./two_change_product 31
~~~

The outputs in order are

~~~text
prime-power pairs 7214034 traces 28856136 higher precision checks 98
prime-power pairs 14194799 traces 56779196 higher precision checks 155
prime-power pairs 27934831 traces 111739324 higher precision checks 294
~~~

Every higher precision test succeeds. Together with the original
interval these runs cover 56,800,678 pairs and 227,202,712 traces.

## 4. Bounding the larger slope and the corner root

Temporarily order the slopes as $\rho\le\sigma$, exchanging
the indices and powers as in [the two height estimates](alternating-steps.md#1-two-height-estimates).
Use base-two logs and their notation $H=a+b=\log(AB)$,
$P=\rho a$, $Q=\sigma b$. The row at 825 gives
$\rho<825$, since $H>31$. For consecutive rows starting
at $R,T$ with $R\le\rho<T$, write $U$ for the smaller of 78
and the threshold at $R$, using the [weighted bound](weighted-overlap.md).
Thus $31<H<U$. Use the value of $m_0$ at $R$.
Write $c(V),\epsilon(V)$ for the bounds in §1 of the alternating determinant with $H_0=V$.
Taking $V=31$ gives
$$
      \frac{\sigma}{\rho}=\frac{Q}{\rho b}
            \le\frac{c(31)+\epsilon(31)}{1-c(31)}
            <\min(11,4100/T).
$$
For the height, take $V=H$ in those same elementary estimates.
Both $Vc(V)$ and $V\epsilon(V)$ are increasing affine functions.
Therefore
$$
   2\log x=H+P+Q
      \le H(1+\rho(2c(H)+\epsilon(H)))
      <U(1+T(2c(U)+\epsilon(U)))<45100 .
$$
The [rational check](alternating_steps.py) verifies both strict
numerical comparisons for all 25 intervals and $2^{22550}<10^{6800}$.
Run it with Python 3 from this directory. The final line reads
`combined height and both slopes verified`.
