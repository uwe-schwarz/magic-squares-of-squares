# Weighted overlap through minimum slope 125

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Under the seven-root assumptions with two changes, the product
satisfies $AB<2^{78}$. Use the bounded-slope certificates through
68 and the [alternating determinant](alternating-steps.md) from
125. By exchanging the sides arrange $68\le\rho\le125$ and
$\rho\le\sigma$. Suppose $H=\log_2(AB)\ge78$, and put
$\beta=(\log_2 B)/H$. The same height recurrence as in §1 of the
alternating determinant with ten steps gives
$$
     \sigma\beta H\le1.1(\rho(1-\beta)H+3)+11(H+7),\qquad
     \beta\le b(\rho,\sigma)=
       \frac{1.1(\rho+3/78)+11(1+7/78)}{\sigma+1.1\rho}.
$$
For $\sigma\ge173$ this increases with $\rho$ and decreases with
$\sigma$. For fixed $h>0$, $(\sigma-h)b(\rho,\sigma)$ increases
with $\sigma\ge h$.

Use the [bounded-slope checks](two-changes-range.md) with two
minor modifications. First, allow lower bounds $e,f$ for the
normalized orders at $p,q$ to differ. For a strip use the same
two endpoint conditions at $p$ with order $e$, and test the main
term at $q$ up to degree $d+f-1$ in $X^d F$. The expansion errors
have order at least $\sigma-d$, so the lower bound $f$ applies
when $\sigma\ge d+f$. These arguments allow negative orders.
Second, one may bound a whole strip row using either the original
monomial bound or $9^b(5.83)^{|i|}8^{|j|}$ for $X^i u^j W^b$,
by the same real estimates. For each family, a row is nonzero
by the test modulo three. Taking its norm yields
$$
             \log_2|F|\ge H(e-(e-f)\beta).
$$

Run `python3 weighted_overlap.py` from this directory. The
[checker](weighted_overlap.py) reads the [six families](weighted_overlap.json)
in the order first square, first three strips, second square, last
strip. It verifies the following bounds. Each
number $L$ in the last column means $\log_2|F|<L$.

| Square | $d$ | $e=f$ | $L$ |
|---|---:|---:|---:|
| $[68,173]^2$ | 116 | 23 | 570 |
| $[95,285]^2$ | 165 | 31 | 1244 |

| Strip interval | $d$ | $n$ | $e$ | $f$ | $L$ |
|---|---:|---:|---:|---:|---:|
| $[68,71]$ | 108 | 3 | 35 | 35 | 908 |
| $[78,95]$ | 120 | 2 | 31 | $-9$ | 1241 |
| $[95,105]$ | 130 | 2 | 38 | $-19$ | 1459 |
| $[105,125]$ | 145 | 2 | 31 | 0 | 1639 |

For $68\le\rho\le95$ use the first square up to $\sigma=210$.
For $95\le\rho\le125$ use the second square up to $\sigma=330$.
Indeed a square ending at $h$ retains order $e$ at $p$ and gives
order at least $e-(\sigma-h)_+$ at $q$. Every Laurent term in
$X,Z$ has exponent of $Z$ at least $-1$, so increasing the weight
of $Z$ loses at most this amount. For a cutoff $s$ and the upper
endpoint $r$ of the indicated range of $\rho$, the resulting
lower bound $78(e-(s-h)b(r,s))$ exceeds $L$ in both instances.

In the ranges $\sigma\ge210$ and $\sigma\ge330$ respectively,
use the two corresponding strips. Extend the first strip to
$\rho\le78$ using that every Laurent term in $X,u$ has exponent
of $u$ at least $-3$. This retains order $35-3(78-71)=14$,
giving at least $78\cdot14$ bits. For each other strip with
right endpoint $r$ and the corresponding cutoff $s$, the lower
bound $78(e-(e-f)b(r,s))$ exceeds $L$. This completes the proof.

## A further lower bound on the smaller slope

Now use only $H>31$ from the
[extended product test](two-change-interval.md#2-three-more-intervals).
Assume $68\le\rho\le73$ with $\rho\le\sigma$. Up to $\sigma=173$,
the first square gives $23H>570$. Otherwise use the first strip,
which applies since $173>108+35$. Its order at $p$ is at least
$35-3(73-71)=29$ and its order at $q$ is at least $35$.
By §1 of the alternating determinant with $R=68,H_0=31$ we have
$1-\beta<0.89$. Thus
$$
      \log_2|F|\ge H(35-6(1-\beta))>31(35-6\cdot0.89)>908 .
$$
Each case contradicts the corresponding real bound. This proves
$\min(\rho,\sigma)>73$ independently of the upper bound on $H$.
