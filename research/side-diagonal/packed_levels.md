# Packing four lists and measuring scalar rows

**Proposed proof, AI-generated and unrefereed.**

The lemmas here are independent of any grid. Use base-two logarithms.

## 1. Four uniform margins

Let $W$ be any bounded real random variable of range length
at most two. We can put four variables $U_1,\ldots,U_4$,
each uniform on $[0,1]$, on an extension of the probability space
so that
$$
          \sum_{j=1}^4 U_j+ W=2+\mathbf EW
          \quad\text{almost surely}.                           \tag{1}
$$
In particular all random variables used to construct $W$ keep
their existing joint law.

For a proof put $Z=\mathbf EW-W$. First decompose its law into
centered two-point laws, allowing a point mass at zero.
Explicitly, write $\mu_+(da),\mu_-(db)$ for the laws restricted
to $Z=a>0$ and $Z=-b<0$, using positive $a,b$. If their common
first moment $c$ is positive, use mixing measure
$$
       (a+b)\,\mu_+(da)\,\mu_-(db)/c
$$
on the two-point laws with masses $b/(a+b),a/(a+b)$ respectively.
Its two marginals after this choice give precisely the positive
and negative parts. Equivalently, given $Z=a>0$ choose $b$
according to $b\mu_-(db)/c$, and given $Z=-b<0$ choose $a$
according to $a\mu_+(da)/c$.

In such a component set $l=a+b\le2$. Take $R$ uniform on
$[0,l]$ and $S=R+b\bmod l$. Then $R-S$ has exactly that
two-point law. Conditional on $Z$ take $R$ uniform in the
corresponding part of the interval, so $R-S=Z$. Both
$R-l/2$ and $l/2-S$ are uniform on the centered interval
of length $l$ within this component.

Each of these two variables can be written as the sum of two
uniforms on $[-1/2,1/2]$. Indeed choose two unit vectors in
three-space whose sum has length $l$. Project a uniform point
of the sphere of radius $1/2$ onto the two vectors. Each
projection is uniform by the area of spherical zones. Their
sum is uniform on the desired interval. To prescribe the sum
use uniform angular measure on its latitude circle. For $Z=0$
use opposite pairs. Translating all four projections by $1/2$
proves (1).

In a level count, take a variable $U$ uniform on $[0,1]$
and use levels $1+\lfloor NU\rfloor$. If the associated row
count is at most $c(1-U)+O(1)$ and there are four such lists,
apply (1) to the uniforms $1-U$. This allows any further load of range length at most $2c$.
The total count is then bounded by the mean of the continuous
profiles up to the rounding errors. When using the result to
bound sums of dimensions, take expectations of the pointwise
direct-sum inequalities. No simultaneous integer permutation
of the levels is required.

## 2. Weighted scalar rows

Take the homogeneous polynomial basis in two variables
of degree $n$, scaled in column $i$ by
$w_i=\sqrt{\binom ni}$, $0\le i\le n$. For the univariate
chart $z^i$, the distance of Taylor row $k$ at a real
number $z$ to the span of earlier rows is
$$
                w_k(1+z^2)^{n/2-k}.                            \tag{2}
$$
At infinity reverse the coordinates and use the same formula
at zero. Indeed the vector of basis values at $(x,y)$ has
inner product $(xx'+yy')^n$ with the corresponding vector at
$(x',y')$. Hence it transforms orthogonally under rotations,
since such vectors span. Rotate $(1,z)$ to
$(\sqrt{1+z^2},0)$. The transverse coordinate of the rotated
$(0,1)$ is $1/\sqrt{1+z^2}$. The first $k$ rows after rotation
span the first $k$ coordinate directions. The next diagonal
entry proves (2). The argument is unchanged after tensoring
by a fixed row, apart from the multiplier given by its norm.

For a Laurent polynomial with exponents $-n/2,\ldots,n/2$
and $n$ even, take the normalized Taylor row
$z^k[u^k]F(z+u)$ at $z\ne0$. At lower orders use the same
operator with the respective indices. By the product rule
the residual norm in (2) is multiplied by $|z|^{k-n/2}$.
Thus the resulting scalar norm is
$$
                    w_k |z+1/z|^{n/2-k}.                       \tag{3}
$$
For $z=M+\alpha$, $\alpha^2=1+M^2$, the last absolute value
is $2|\alpha|$. The operator replaces $z^i$ by
$\binom ik z^i$ even for negative $i$. At $0,\infty$ it
preserves the regularized orders. At a finite nonzero point
it loses at most $k$ orders.
