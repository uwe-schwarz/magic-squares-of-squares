# Distinct Taylor pairs for agreement of lines 2 and 3

**Proposed proof, AI-generated and unrefereed.**

Use the hypotheses and notation of the
[adjusted operator proof](agreement_23_large.md), including
its midpoint. We improve its first bound to
$$
          \boxed{\ell/h\ge2\cdot10^6\quad\Longrightarrow\quad
                                    B<2^{39}.}
$$
The diagonal determinant gains additional orders because the
Taylor pairs in each alternating product must be distinct.
We also shorten the defining lists at two scalar labels.
All logarithms are base two unless specified otherwise.

## 1. Parameters

Assume $H=\log B\ge39$. Use §§1–2 of the adjusted operator
proof with $t<0.26$. Indeed $A^4<(100/41)B$ suffices for
this, and $3H+26<4H$ still holds. The relative weight error
$|\eta-1|<0.0021$ follows by the same 1000 steps. In the
interpolation of §3 there, take
$$
 \begin{gathered}
 J_0=10^7,\quad N=\lfloor J_0\omega\rfloor,\quad
 \mu=2/3,\quad\kappa=2/5,\quad f=\kappa^2/8=1/50,\\
 U=1+\mu^2+2f,\quad L=\lceil UJ_0/4\rceil+10,\quad
 d=4L-2,\quad n=\text{least even integer at least }N+2d .
 \end{gathered}
$$
Thus $N\ge4\cdot10^{13}$, $d<1.485J_0$ and $n/N<1.00000075$.

At the two scalar labels $0_\delta$ put $s=\mu$ and at the
two labels $\infty_\delta$ put $s=1$, using $s$ here for
a real cutoff. The defining rows use lengths
$$
                  a_j=\max(0,\lceil sN-j\omega\rceil).
$$
Keep the target rows and lengths $r_v$ of §3 with our new
$\kappa$. In particular $0\le v<J_0/10$. The clearing
and real row estimates of §4 there hold unchanged, since
$j<J_0$ for all defining rows and $H\ge39$.

## 2. Coupling the six levels

At level $1+\lfloor Ny\rfloor$ with $y$ uniform on $[0,1]$,
the counts divided by $J_0$ have profiles
$$
      (\mu-y)_+,\qquad 1-y,\qquad (\kappa-y)_+/4
$$
at $0_\delta,\infty_\delta,P_\lambda$ respectively,
with excesses at most $2/J_0,2/J_0,1/J_0$ respectively.
We couple the six uniforms so that the profiles sum to $U$.

Take the first full profile $V=(b+t_0)/9$ with $b$ uniform
on $0,\ldots,8$ and $t_0$ uniform on $[0,1]$, independent.
For $b$ in increasing order take the following pairs:
$$
       (1,5),(2,4),(4,2),(5,1),*,*,*,(0,3),(3,0).
$$
For an entry $(i,j)$ take the two shortened profiles
$A=(i+z)/9$, $B'=(j+1-z)/9$ with independent uniform $z$
on $[0,1]$. At a star put $A=B'=0$. Each has the required
distribution, since both lists of indices permute $0,\ldots,5$.
For a zero profile choose its level parameter uniformly on
$[\mu,1]$. Now
$$
             V'=V+A+B'-\mu^2
$$
is uniform on $[0,1]$. Indeed its nine intervals are a
permutation of the original intervals, with new indices
$3,4,5,6,0,1,2,7,8$.

Use level parameters $a=\{10V'\}$ and $\{\kappa-a\}$ at
the two targets, writing braces for fractional part. Their
profiles sum to $\mathbf1_{\{a<\kappa\}}/10$ almost surely.
The exceptional value $a=\kappa$ has probability zero and does
not affect the averaging inequality. Thus
$$
       V''=V'+\mathbf1_{\{a<\kappa\}}/10-\kappa^2/4
           =(\lfloor10V'\rfloor+\{a-\kappa\})/10
$$
is again uniform. Use $1-V''$ as the second full profile.
This completes the coupling as $\kappa^2/4=2f$.

The six lists therefore have combined length at most
$UJ_0+10\le4L-5$. Their direct sum, the averaging inequality,
the dual differential argument and completion to a square
matrix apply verbatim as in §3 of the adjusted operator proof.

## 3. Alternation at a diagonal place

Work at one place over $q$, dividing orders by $h$. Fix
one scalar target and its matching label. After the row
subtractions of §5 of the previous proof, each target row
in this group is a convergent sum indexed by pairs
$$
     j\ge0,\quad 0\le i\le n,\qquad i+j\omega\ge sN .
$$
For a fixed pair the summands in **all** rows of the group
are multiples of a single tensor row $J_j\otimes Z_i$.
Here $J_j$ is the arithmetic Taylor row in its regular frame
and $Z_i$ the scalar Taylor row of the Laurent basis in its
label frame. In fact expand the framed product in the two
local parameters, then apply the arithmetic operators and
the normalized scalar Taylor operator to the powers and the
inverse frames. The tensors are constant in these parameters.
Terms with $i<a_j$ are multiples of defining rows and may
be removed. The scalar expansion is polynomial in its frame.
Convergence for the arithmetic series, also after the fixed
number of operators, follows from $\omega>4$.

Write $e=i+j\omega-sN$. Repeating the order calculation of
§5 for a single summand gives at least
$$
              sN-4J_0+(1-4/\omega)e
              -\begin{cases}
                    k+v\omega & \text{at the first end},\\
                    n/2+(L+2v)\omega & \text{at the second end}.
                \end{cases}                                      \tag{1}
$$
Indeed $i+j(\omega-4)\ge(1-4/\omega)(sN+e)$ and
$N/\omega\le J_0$. Multipliers of the arithmetic derivatives
have exactly the same order bounds as before, independent
of the pair.

Let $T=\sum_{v\ge0}\max(0,r_v)$ be the group size. The
lower-left rectangles for $4v/J_0+k/N\le\kappa-1/N$ give
$$
                T/(J_0N)\ge(\kappa-1/N)^2/8>f-10^{-12}.
$$
By multilinearity, only selections of **distinct pairs**
can contribute to the determinant within this group. One
can first truncate the expansions and then pass to the limit.
For any $0\le y\le f/s$ let $M(y)$ count all pairs with
$0\le e\le yN$. Dropping $i\le n$ gives
$$
        \frac{M(y)}{J_0N}\le sy+\frac{y^2}2+\frac y{J_0}
                                 +\frac2N
                    < sy+\frac{y^2}2+4\cdot10^{-9}.
$$
Indeed at $x=j\omega/N$ the interval for $i/N$ has length at
most $\max(0,\min(y,s+y-x))$. Integrate this decreasing
function, allowing the left-endpoint error $y/J_0$ and
one extra integer per $j$ for fewer than $2J_0$ indices.

In any contributing selection, integrate the lower bound
$T-M(y)$ on the number with $e>yN$ to get
$$
 \frac{\sum e}{J_0N^2}\ge
     \frac{f^2}{2s}-\frac{f^3}{6s^3}
        -(10^{-12}+4\cdot10^{-9})\frac f s .
$$
The sum of these bounds for $s=\mu,1$, multiplied by
$1-4/\omega$, exceeds $0.02470 f$. The same estimate applies
independently to both targets and to all lifts.

## 4. Product formula and real bounds

Keep the normalization $\mathcal L$ of §5 there, using
$2J_0N^2$. Before the surplus in (1), the sum of orders
for one target row at the two ends of both primes with
the same weights as before, divided by $NH$, is at least
$$
 \begin{aligned}
 1+\mu-\frac{n}{2N}-\frac kN
    -(L+3v+\eta(L+v))\frac\omega N-\frac{8J_0+16tv}N
 &\ge\beta-0.00101-\frac kN-\frac{4v}{J_0},\\
 \beta=\mu-\mu^2/2-f&=191/450 .
 \end{aligned}
$$
Here $(L+v)/J_0<0.472$ and $\omega/N\le(1+1/N)/J_0$.
This bound is positive on the target triangle. Integrate
over the triangle shortened by $1/N$ and add the surplus.
As in the previous proof there are two targets and the
place weight is $1/2$. We obtain
$$
 \frac{\mathcal L}H\ge
    \frac{(\kappa-1/N)^2}{16}
           (\beta-0.00101-2\kappa/3)+\frac{0.02470 f}2
                   >0.0018146 .                                  \tag{2}
$$

For the real determinant keep the three scalar cost functions
of §6, now with the three profiles of §2 above. With $I$
as in that proof the result is
$$
 \begin{aligned}
 \mathcal L
 &\le\frac{I(\mu)}2+\frac{\mu^2}4-\frac{\mu^3}6
      +\frac{I(\kappa)}8+2.5f(1/2-\kappa/3)
      -\frac{U-1}{8\ln2}
      +0.00004+0.0000038H\\
 &<0.070586+0.0000038H .                                         \tag{3}
 \end{aligned}
$$
The full profiles at infinity give $1/(8\ln2)$ before
subtracting the column scaling $U/(8\ln2)$. For clarity
the error allowances are as follows.

* Write $\delta=2d+1$. The binomial and exponent errors per
  scalar row after division by $N$ are less than $0.000020$,
  since $(\log(4n)/2+1.25)\delta/N$ is bounded above by
  $26\delta/(4\cdot10^{13})$. Use monotonicity at the
  smallest $N$.
* The row count ratio $d(n+1)/(2J_0N)$ is below
  $U/2+0.000004$. The count errors of the six profiles are
  each below $0.000001$ and the scalar costs are below two.
  On the same scale fewer than $0.00001$ coordinate rows
  are added, each with log norm at most $n/2$.
* The arithmetic rows cost less than $0.0000038H$ after
  normalization by the $20J_0H$ estimate. The Riemann sum
  and column scaling errors together are below $10^{-7}$
  by the same variation estimates as in §6.

Now (2) and (3) contradict $H\ge39$. The
[exact check](agreement_23_distinct.py) verifies the numerical
margins with rational bounds on the logarithms. Run with
standard Python and assertions enabled.

~~~sh
python3 -B agreement_23_distinct.py
~~~
