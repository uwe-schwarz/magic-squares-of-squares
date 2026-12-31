# Bounding the side power by reversing the genus-one quotient

**Proposed proof, AI-generated and unrefereed.**

Use the hypotheses and coordinates of
[the adjusted operator proof](agreement_23_large.md).
In particular $x=p^kq^\ell$, $A=p^g$, $B=q^h$, both shared
powers are strictly partial, and lines 2 and 3 agree.

**Theorem.** Under these hypotheses
$$
          \ell/h\ge10^7 \quad\Longrightarrow\quad A<256 .
$$
For a full grid of nine distinct positive squares, with
natural logarithms, the uniform conclusion sharpens to
$\boxed{\ln\ln x<53}$. This leaves individual solutions open.

We retain just the first radical of the genus-three curve.
Its quotient admits a reversal that pairs two scalar evaluations.
We use all four places and keep track of the smaller logarithm.
Use base-two logs up to §5.

## 1. An elliptic quotient with a reversal

Suppose $\ell/h\ge10^7$ and $A\ge256$. By the preceding theorem
and $0.41 A^4<B$,
$$
 30<H=\log B<47,\quad 8/47<t=(\log A)/H<0.261,\qquad
                   \omega=2\ell/h\ge2\cdot10^7 .
$$
For $\eta=2k\log p/(2\ell\log q)$ we have
$|\eta-1|<0.001$. Indeed repeat §1 of the preceding proof
with 2000 steps. Here $3H+26<4H$ and
$$
 |\eta-1|\le
  \frac{(\omega+t+8/H)/2000+4\cdot2001+2t+8/H}{\omega}.
$$
Put $c=t/\eta$, so $0.17<c<0.262$.

Use $X,D,G$ as in that proof. With $X$ fixed, retain
$$
 R=X^2-1,\qquad J(s)=R(1-s^2/X^2)+6s,\qquad
                       G^2=J(s)^2-4s^2 .
$$
This degree-two cover has genus one by the four simple branch
values. Use the same charts $m,u,G_*$ as before, and the basis
$$
   s^i f,\qquad f=1,G,\quad -L\le i\le L-w(f),\quad w=0,2
$$
for poles of order at most $L$ at all four points over zero and
infinity. Its size $d=4L$ is the Riemann–Roch dimension. Any
initial lists at distinct points of combined length at most
$d-1$ are independent. Frame by multiplying by $u^L$ at each
end. For each end take the two lists of Taylor rows $J_j$
at $G_*(0)=m^2-1$ for $q$ and $G_*(0)=-(m^2-1)$ for $p$.

The scalar line has coordinate $M$ with labels $0,\infty$
for the two $q$ lists in that order, and $\epsilon$ for
**both** $p$ lists, where $X$ is close to $\epsilon=\pm1$ to
order $2g$. The targets are
$$
 \begin{array}{c|cc}
     M&s&G\\ \hline
     X&D&G\\
     1/X&-X^2/D&X^2G/D^2 .
 \end{array}                                                     \tag{1}
$$
In the second row $J(-X^2/D)=-X^2J(D)/D^2$, so both points
lie on the curve. The scalar coordinates are distinct from
each other and the three labels. The curve coordinates are
distinct and off the four fixed points, by the orders of $D$.

Use the same order scales as before, dividing by $h$ at $q$
and by $2g$ at $p$. At every place the label of reduction of
the scalar target selects a matching list at the corresponding
arithmetic end. Indeed the reversal exchanges the ends and
preserves the branch sign, since
$$
           \frac{-G/X^2}{X^{-2}-1}=\frac G{X^2-1}.
$$
The two orders of $u$ over $p$ remain $\omega_p=\omega/(2c)$.
Over $q$ they are $\omega$ in the first row and $\omega-2$
in the second. The coefficients of the framed lists and $G_*$
have order at least $-4j$ at index $j$ over $p$ and in the
first row over $q$ as before.

At **both** places over $q$ in the second row, the matched
chart has $\operatorname{ord}(m)=-1$. Write $R_*=m^2-1$.
The constant term $G_*(0)=R_*$ has order $-2$. In contrast,
the normalized series $G_*/R_*$ is integral since its square is
$$
       (1+6u/R_*-u^2/m^2)^2-4u^2/R_*^2
$$
and $m^{-1},R_*^{-1}$ are integral, with $q$ odd. Thus the
coefficient of any index in the framed basis has order at
least $-2$, as each entry contains at most one $G_*$.

For curve derivatives take $\Delta=Gs\,d/ds$. It is nonzero
at both targets, so using $\Delta^v$ in place of Taylor rows
preserves initial spans. We have
$\Delta G=s(J\,dJ/ds-4s)$, a polynomial.

## 2. Interpolation

Put
$$
 \begin{gathered}
 J_0=10^7,\quad N=\lfloor J_0\omega\rfloor,\quad
 \kappa=4/11,\quad U=1+c(2+\kappa^2),\\
 L=\lceil J_0 U/4\rceil+10,\quad d=4L,\qquad
 n=\text{least even integer at least }N+2d .
 \end{gathered}
$$
Here $N\ge2\cdot10^{14}$, $d<1.56J_0$ and $n/N<1.0000002$.
Use a column of $d$ scalar Laurent polynomials in $M$ with
exponents $-n/2,\ldots,n/2$. Impose the following rows.

* At each label take each associated $J_j$ for prime $i$
  with $a_{ij}=\lceil N-j\omega_i\rceil>0$, where
  $\omega_q=\omega$. Apply this row to the scalar column and
  take the first $a_{ij}$ Taylor coefficients, multiplying by
  $M^{n/2}$ at each finite label and by $M^{-n/2}$ at infinity.
* For each pair (1) take the arithmetic row after $\Delta^v$
  at that point. Apply it to the scalar column and take the
  coefficients of $z^k$ at $M=M_{\rm target}(1+z)$ for
  $0\le k<r_v=\lfloor N(\kappa-v/(cJ_0))\rfloor$, $v\ge0$.

Here $k$ denotes a Taylor index through §4. To prove independence
use the Wronskian argument of
[the earlier interpolation](agreement_23_large.md#3-simultaneous-interpolation).
At level $1+\lfloor Ny\rfloor$ with $y$ uniform, the row counts
at each $q$ label, the $p$ label and each target are at most
$$
      J_0(1-y)+2,\qquad 4cJ_0(1-y)+4,\qquad
                  cJ_0(\kappa-y)_++1
$$
respectively. Couple the variables as follows.

At the two targets take $a$ and $\{\kappa-a\}$ for one
uniform $a$, using fractional part. Their continuous profiles
after division by $J_0$ sum to $c\kappa$ for $a<\kappa$ and
zero otherwise. Take an independent uniform integer $b$ from
zero through ten. At $p$ take $1-y=(b+a)/11$. The combined
continuous load of the targets and $p$ becomes
$$
   c\kappa(b+a+\mathbf1_{\{a<\kappa\}})
       =c\kappa(b+\{a-\kappa\})+c\kappa^2 ,
$$
uniform on an interval of length $4c<2$ with mean
$c(2+\kappa^2)$. By the [sphere construction](packed_levels.md#1-four-uniform-margins),
its centered negative is the sum of two centered uniforms
on $[-1/2,1/2]$. Use them as the two $1/2-y$ at the $q$ labels.
Thus the combined length is at most $J_0 U+10<d$.

The five constant spaces form a direct sum. Intersect with any
constant space of dimension $w$ and average, obtaining $Nw$
as the upper bound for the sum of intersection dimensions.
A relation would now give the dual differential and a Wronskian
with $nw\le Nw+5w(w-1)/2-w(w+1)$ for $1\le w\le d$,
contradicting $n\ge N+2d$. Complete the independent rows with
coordinate rows to a square matrix of size $d(n+1)$.

## 3. Finite places

Use the defining-row multiplier $B_0$ of
[the preceding proof](agreement_23_large.md#4-clearing-and-estimates-on-the-fixed-rows).
Here $j<J_0$ and the scalar label $\epsilon$ is an integer,
so this clears the rows. The target rows are integral outside
$p,q$, since every Laurent power and its derivatives at (1)
are integral there. Let $\mathcal D$ be the resulting nonzero
determinant over $K=\mathbf Q(\sqrt2)$.

Use [the diagonal subtraction](agreement_23_large.md#5-the-gain-at-finite-places)
at **both** primes. At each place over $i$ subtract local
combinations of the matched defining rows. The resulting
order of a target row is at least
$$
 N-6J_0-L\Omega_i-2v\Omega_i\,\mathbf1_{\rm second\ end}
                 -\begin{cases}
                    n/2 &i=q,\\
                    k&i=p,
                  \end{cases}
$$
where $\Omega_i$ is the actual order of $u$ in §1.
The Euler multiplier is $G_*$ or $G_*/u^2$. At the ordinary
charts, $\Omega_i=\omega_i$ and $N/\omega_i\le J_0$.
Hence $j(\omega_i-4)+\max(0,a_{ij})\ge N-4J_0$.
At the reversed target over $q$ we instead charge two units
for the possible $G_*$ in the basis and two more per Euler
multiplier. Euler differentiation of the normalized factors
preserves integrality, and the term $u^{-2}$ at the second
end is charged separately in the displayed bound. Thus
$$
  j(\omega-2)+\max(0,a_{qj})-2(v+1)
       \ge N-2J_0-2(v+1)>N-6J_0 ,
$$
since $v<cJ_0\kappa<J_0/10$. For $j\ge J_0$ use
$J_0\omega\ge N$ and monotonicity of $j(\omega-2)$.
The scalar derivative preserves each regularized
power at zero or infinity, losing the frame cost $n/2$ at
both $q$ places. At the label $\epsilon$ the scalar parameter
has order one at either $p$ place, and the loss is at most $k$.

Let $\mathcal L$ be the average of $\log|\mathcal D|$ over
the two real embeddings, divided by $J_0 N^2$. For a target
sum the four orders with weights $H,2tH$ at $q,p$ respectively.
Dividing by $NH$ gives at least
$$
 2+4t-\frac nN-4t\,\frac kN
    -(1+\eta)(2L+2v)\frac\omega N-\frac{12J_0(1+2t)}N
 \ \ge\ t\left(1.864-\frac{4k}N-\frac{4v}{cJ_0}\right).
$$
For the last inequality, replacing $n/N,\omega/N,4L/J_0$
by $1,1/J_0,U$ and dropping the last error costs under
$0.00005t$. With $a=v/(cJ_0)\le\kappa$ the result divided
by $t$ differs from
$2-\kappa^2-4k/N-4a$ by
$$
        -\frac{\eta-1}{2t}\big(1-(2+\kappa^2)c\big)
                       +\frac{2(\eta-1)}\eta a ,
$$
of absolute value below $0.0027$.

The product formula gives weight $1/2$ per place, canceled by
the two target triangles. In the nonnegative quadrant with
$a=v/(cJ_0), b=k/N$, the lower-left rectangles cover
$a+b\le\kappa-1/N$. The summand is positive and decreasing
on $a+b\le\kappa$. Integrating yields
$$
     \mathcal L\ge tcH\frac{\kappa^2}2
                   (1.8639-8\kappa/3)>0.0591\,tcH .             \tag{2}
$$
The slack of $0.0001$ covers the omitted strip of width $1/N$.

## 4. Real places

Use the [weighted scalar norm lemma](packed_levels.md#2-weighted-scalar-rows)
and write $h_2,I$ for the functions of
[the preceding determinant](agreement_23_large.md#6-the-real-determinant).
Scale the scalar columns by the square roots of the binomial
coefficients as there. For each constant arithmetic row,
project each scalar Taylor row off the preceding orders.
Writing $b=k/N$, the limiting counts and costs are
$$
 \begin{array}{c|c|c}
    \text{point}&\text{count divided by }J_0&
         \text{upper log norm divided by }N\\ \hline
    0,\infty\text{ each}&1-b& h_2(b)/2\\
    \epsilon&4c(1-b)&h_2(b)/2+1/2-b\\
    \text{each target}& c(\kappa-b)_+& h_2(b)/2+3(1/2-b).
 \end{array}
$$
In the last line use $X+1/X<8$ and $k<n/2$.
The table concerns the scalar part alone. The following
allowances make the estimates explicit.

* The count in each row differs by less than $0.000001$
  after division, using ceilings for the labels and
  $0\le v\le cJ_0(\kappa-(k+1)/N)$ for the targets.
  Since $d(n+1)/(J_0N)<U+0.000005$, fewer than
  $0.000012J_0N$ coordinate rows are added. Each costs at
  most $n/2$ bits.
* The binomial and exponent errors per row are below
  $0.00001 N$ since $n-N\le2d+1$ and
  $(n-N)\log(4n)/N<0.000008$.
  The variation errors in replacing sums divided by $N$
  with integrals cost less than $100/N$ after normalization.
  The column scaling subtracts at least $U/(4\ln2)-10^{-8}$.
  These follow from the same entropy estimates as before.
* The log norms of the constant rows, including the clearing
  at labels, are at most $20J_0 H$. The series use only the
  $G$ radical and the previous bound applies. At either target
  the magnitudes of $s,s^{-1},G$ are below $2^{24}$ by (1)
  and the bounds on $X,D,G$. The derivation on these variables
  has degree at most four and coefficient sums below $2^{40}$.
  Each step costs at most 70 bits of coefficient sum since
  the degree stays below $2J_0$ by $v<cJ_0\kappa$.
  Thus these row norms contribute at most
  $1.56\cdot20J_0H/N<0.000074$ after normalization.

Hadamard's inequality now gives
$$
 \begin{aligned}
 \mathcal L
 &\le I(1)+4c\big(I(1)/2+1/12\big)
       +cI(\kappa)+3c\kappa^2(1/2-\kappa/3)
       -\frac U{4\ln2}+0.00015\\
 &=c\left(\frac13+I(\kappa)+3\kappa^2(1/2-\kappa/3)
                   -\frac{\kappa^2}{4\ln2}\right)+0.00015\\
 &<0.469 c .
 \end{aligned}
$$
Indeed $I(1)=1/(4\ln2)$ and the parenthesis is below $0.46766$.
With (2) we obtain $\log A=tH<0.469/0.0591<8$, a contradiction.

## 5. The height bound

Use natural logarithms and the notation of
[the uniform height proof](agreement_23_large.md#7-a-uniform-height-bound).
For $m<10^7$ that proof still gives $\ln T<24$ for $T=\ln x$,
using $\ln101+(3m+1)480\ln2<e^{24}$ in its middle range.
For $m\ge10^7$ we have $p\le A<256$. If $g>1$, necessarily
$p=7$ and $g=2$ since $p\equiv\pm1\bmod8$. Thus
$$
 \ln A+g\ln\xi\le
           \max(\ln256+\ln\xi,2\ln7+2\ln\xi)<7.43.
$$
The three logarithmic heights in that proof are now bounded
above by $43,17.2,0.89$ respectively, using $B<2^{47}$.
Substituting these parameters in the same three-factor estimate,
$$
 \frac T{\ln(5T)}
 \le1.002\cdot6\cdot10^{16}\frac{256}{\ln256}
                    \,43\cdot17.2\cdot0.89
 <1.85\cdot10^{21}<\frac{e^{53}}{53+\ln5}.
$$
This gives the stated uniform conclusion.

The [exact parameter check](agreement_23_side.py) uses the
earlier Python check in the same directory.

~~~sh
python3 -B agreement_23_side.py
~~~
