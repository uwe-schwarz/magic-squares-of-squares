# Signed roots beyond the first midpoint intervals

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use [the opposite endpoint hypotheses and orientation](midpoint-opposite.md).
In particular the exceptional row on $a,b,c,d$ is
$(m,\zeta k,k,-k)$ with $|m|<k$, the missing matching direction
is $(1,-\epsilon,1,-1)$, and the block $N$ of the other matching
direction $(1,-\epsilon,-1,1)$ is a prime power. Both nonmatching
blocks are unrestricted. Write $\delta=\epsilon\zeta$.

**Theorem.** For $\delta=-1$ and $6A<B<13A$, a square
$L_b$ requires $\sigma=-1$ in the notation of
[the two local parameters](midpoint-opposite.md#2-two-local-parameters).
Here $A=k-m$, $B=k+m$, so $5k/7<m<6k/7$.

## 1. Signs and coordinates

Suppose $L_b$ square and $\sigma=1$. Use the
[thirteen integral functions](intermediate-plus.md#1-additional-basis-entries)
with $\eta=1$, and write $\nu$ for the sign called $\delta$ in that
definition. In particular
$$
\begin{aligned}
   x&=\mathrm i a,\qquad y=\mathrm i b,\qquad
   (A_1,A_2,A_3,A_4)=(R_a,\epsilon R_b,R_c,R_d),\\
   K&=2(\Re Z_a)h_+,\qquad L=2(\Re Z_a)h_-,\qquad
   H=h_+h_-=\nu\Re(Z_cZ_d),\qquad
   h_\pm^2=A_1\pm(A_3-A_4)/2 .
\end{aligned}
$$
Keep the degree, real weight $W$, monomial parity and integrality
away from the center from that proof.

At a center prime take the place with a pole of $Z_a$. Put
$z=1/x$, $t=y/x$. A prime on a symbol denotes multiplication by
$z$. The four radicals $A'_j$ are the roots of $u^2+z^2$ for
$u=1,t,1+t,1-t$ in that order. Their leading signs relative to $u$
are as follows.

| Chart | Row | Signs |
|---|---|---|
| X | $(1,\epsilon,-1,-1)$ | $+,+,-,-$ |
| W | $(1,\epsilon,1,1)$ | $+,+,+,+$ |
| Z | $(1,-\epsilon,-1,1)$ | $+,-,-,+$ |
| Y | $(m,-\epsilon k,k,-k)$ | $+,-,+,-$ |

Here Y is the exceptional prime. There $A=k-m$, $B=k+m$,
and $m>0$. Thus $z$ and $v=1/t$ have respective orders $B-A$
and $2A$. The relations $A'_3\sim1+t$, $A'_4\sim t-1$ have
errors of positive order, since the sums with their respective
leading terms have order $-2A$ and the differences of squares
equal $z^2$. Thus $(A'_3-A'_4)/2\sim1$ and $h_+^2\sim Z_a^2$.
Choose $h_+/Z_a\sim-1$ here, giving $K'\sim-2$.
At Z choose $h_-/Z_a\sim-1$, giving $L'\sim-2$. These choices
are independent.

For the nonvanishing check at three use the same sixteen constant
substitutions as for the thirteen entries. Indeed all offsets vanish
modulo three by the square conditions $1\pm j$. The three full
slots $b,c,d$ give a common sign $e_0=\pm1$ for $R_b,R_c,R_d$
modulo three by the [norm calculation](steep-edge.md#3-local-calculations-at-two-and-three).
Then $R_a\equiv1$ by the squares $h_\pm^2$. These congruences
for the four real parts hold modulo nine, since their squares
are one there. Hence the five values $A_2,A_3,A_4,K,L$ modulo
nine are $\epsilon e_0,e_0,e_0,2i,2j$ with $i,j$ signs and
$H\equiv ij$. In the notation of the thirteen entries,
$K_0,L_0,J,J_1$ vanish modulo three. Indeed $Z_a$ is real
modulo three and $Z_c,Z_d$ are both real or both purely imaginary.
Also $H_1\equiv e_0 H\pmod9$, using
$H_1-H=2\nu\Im Z_c\Im Z_d$ in the first case and
$H_1+H=2\nu\Re Z_c\Re Z_d$ in the second.
The prescribed monomial parity therefore yields the same
substitutions modulo nine.

## 2. A signed expansion at the midpoint

For a degree parameter $n$ and a polynomial $F$ keep the four
series from [the previous boundary calculation](intermediate-plus.md#2-boundary-calculations),
so that
$$
          4t z^n F=f_0+K'f_1+L'f_2+H f_3.
$$
Use
$$
          z=32t(1-t^2)Q .
$$
At X and W check orders at least $n,n,n,n+1$ in $Q$ for the
four series respectively. At Z use the preceding Z calculation,
interchanging $A'_3,A'_4$ in the root formula
and interchanging $f_1,f_2$ after forming all four sums.
These tests give integrality at the full blocks. In particular
the nonmatching tests do not prescribe any signs of $h_\pm$
at those blocks.

At Y take
$$
      I=2(z+A'_1)/K',\qquad
      F_0=f_0+K'f_1,\qquad F_1=f_3+zIf_2 .
$$
Here $K'$ is expanded at $-2$ and $L'=I zH$.
We have $4t z^n F=F_0+H F_1$. To obtain power series at this
place set $Q=v^3 q$, so $z=32(v^2-1)q$ and $q$ has order $B-A$.

For either $F_l$ the coefficient of $Q^r$ is a polynomial in
$t$ of degree at most $3r+n+1$. Indeed the corresponding
coefficients of $A'_j$ have degrees at most $3r+1$ by
the binomial expansion, since $32t(1-t^2)$ is divisible by
each $u$ above. The coefficients of $A'_1$ have degrees at
most $3r$. So do those of $A'_3-A'_4$, whose constant term
in $Q$ is 2 and whose positive terms have degrees at most
$2r+1$ by the linear factors $1\pm t$. The bound $3r$
therefore holds also for $K'$ and $I$ by their recurrences.
Each preliminary sum for an entry of degree $d$ has bound
$3r+n-d$ from its monomials. The displayed formulas for
$f_0,f_1,f_2,f_3$ in the previous calculation now give the
claimed bound for $F_l$.
Thus $v^{n+1} F_l$ becomes a power series in $q,v$ by replacing
$Q^r t^j$ with $q^r v^{n+1+3r-j}$, including the multiplier.

We have $H$ integral at Y since $Z_c Z_d$ is a unit.
Set $U=H^2$. The expressions
$$
   D=(A'_3-A'_4)/2,\qquad
   D^2=1+z^2-z^2U,\qquad
   D^2((A'_3+A'_4)/2)^2=t^2
$$
give
$$
          (1-v^2)U=1+z^2 v^2(U-U^2).
$$
Hence $H\equiv s$ at this place for one of the signs $s=\pm1$.
In fact $s=\sigma$. Our $h_-$ has the opposite sign to the
root used to define $T$ in the cited proof, so that
$T=-h_-/Z_a$. At the pole of $\lambda$ used here we have
$\bar T=-Z_a h_-\sim H$. Hence at its zero $I=1/T$
reduces to the same sign as $H$ here.

The equation for $U$ with constant term one and the square root
with initial value $s$ have unique series over $\mathbf Z[1/2]$
and specialize to the required values. The code uses $v/2$
as the second variable to perform these calculations with
integer coefficients.

For a nonzero term $q^{n+i} (v/2)^{n+j}$ of
$$
       v^{n+1}(F_0+H F_1)=4v^n z^n F
$$
the resulting lower bound for the order of $F$ is
$$
                 (B-A)i+2Aj .
$$
The indices $i,j$ are both at least $-n$, so the expansion
converges. For a test $(A,B,g)$ with $B>A>0$ the verifier
requires this order bound to be at least $g$. It suffices to
retain exponents of $q$ below $n+\lceil(2An+g)/(B-A)\rceil$
and exponents of $v/2$ below
$\lceil((B+A)n+g)/(2A)\rceil$, using maxima over all tests.
All recurrences after substitution have nonnegative powers,
so discarded terms cannot affect the checks.


## 3. Interpolation and the residual cases

The [verifier](midpoint_far.py) checks the
[coefficient list](midpoint_far.json) at $n=20$ in the basis
order of [the thirteen entries](intermediate_plus.py).
It uses $s=1$ from the contradiction hypothesis. It checks all three full
charts, nonvanishing modulo nine for all sixteen substitutions,
the absolute bound $W$ and the three triples
$$
          (A,B,g)=(1,6,9),\quad(1,9,12),\quad(1,13,4).
$$
The order inequalities combine linearly with nonnegative
coefficients. The first two give order at least $3A+B$ for
$6A<B\le9A$. The last two give order at least
$30A-2B$ for $9A\le B<13A$. Thus the resulting integer
satisfies
$$
        F=p^g J_0,\qquad g=\min(3A+B,30A-2B),\qquad
        0<|J_0|\le\lfloor W/p^g\rfloor.
$$
Since $g>4A$ and $p\ge5$ this leaves finitely many
$(p,A,B)$. The code uses $A\equiv B\pmod2$ and $p\equiv1\pmod4$.

For each remaining triple use all inert primes $q<252$.
The [phase formulas](midpoint-opposite.md#1-orientation) give
$$
   Z_a Z_b^{-\epsilon} Z_c / Z_d=\lambda^{A+2B}.
$$
Work modulo $q$ with $W_j=Z_j^2=R_j+\mathrm i j$.
Enumerate squares of norm-one elements and retain one representative
$Z_j$ per square. Its sign does not affect the bit
$Z_j^{(q+1)/2}$ since $4\mid q+1$. The bits for $b,c,d$
must agree, since each phase has a Gaussian parameter of norm
$e$ and the bit equals the quadratic character of that norm.
Indeed for $Z=\gamma/\bar\gamma$ we have
$Z=\gamma^2/\mathrm N\gamma$ and $\gamma^{q+1}=\mathrm N\gamma$.

Retain the tuples satisfying $c=a+b$, $d=a-b$ and
$$
     W_a W_b^{-\epsilon} W_c/W_d=\lambda^{2(A+2B)}.
$$
Both choices of $\epsilon$ are tested. The representative
$\lambda=(u+\mathrm i v)^2/p$ uses $p=u^2+v^2$ with $u$
odd. Conjugating all phases simultaneously covers the other
orientation of the Gaussian prime. It leaves $F$ unchanged
by the monomial parity.

For each tuple take both roots for $h_+$ and $h_-$ when
available and both signs $\nu$, imposing
$h_+h_-=\nu\Re(Z_cZ_d)$. Evaluate the thirteen entries as in
§1. Flipping the representative of $Z_a$ can be absorbed by
negating both roots, flipping $Z_c$ or $Z_d$ by negating
$\nu$. The choice for $Z_b$ affects only its square. Thus the
lists contain every possible residue of $F$. This calculation
only uses polynomial expressions, even at zero offsets.

Divide each list by $p^g$ modulo $q$ and apply the
[two-list interval sieve](midpoint-seven.md#3-sieve-in-the-finite-interval) to $J_0$.
It combines a subset of the coprime moduli by the Chinese
remainder theorem, then checks each integer in the interval
from the surviving classes against the other moduli.
No nonzero integer survives.

## 4. Reproduction

Run from the repository root with python-flint 0.9.0 and assertions
enabled.

~~~sh
python3 -B research/hadamard/midpoint_far.py
~~~

The output gives the counts of residues modulo nine by divisibility
by three (units first), $\lfloor W\rfloor+1$, the number of triples,
the largest quotient bound and the number of interval trials.

~~~
[12, 4] 499433242392262790347 83 1278549100524192 726770
~~~
