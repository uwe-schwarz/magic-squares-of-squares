# A side and a diagonal at a two-prime corner

**Proposed computer-assisted proofs, AI-generated and unrefereed.**

Take either of the two largest coefficient corners of a primitive
magic grid of nine distinct positive squares. Suppose its root
is $x=p^kq^j$ with distinct primes. Assume that an incident side
has root gcd $A=p^g>1$ and the incident diagonal has root gcd
$B=q^h>1$. The exponents in these gcds may initially be as large
as the exponents in $x$.

The [individual bounds](mixed_individual.md) give
$$
                         g/k<1/20,\qquad h/j<1/20
$$
for every sign pattern. In particular both powers are partial
and $k,j\ge21$. The proof uses the earlier
[minimum bound](mixed_double_change.md), the individual
[one-twelfth side bound](mixed_extension.md) and
[one-twelfth diagonal bound](mixed_high_diagonal.md).
The final steps first treat [the remaining side slopes](mixed_side_tail.md)
and then [the remaining diagonal slopes](mixed_individual.md).

Keeping different orders at the two primes gives the
[stronger side bound](mixed_twenty_one.md) $k>21g$.
Together with $j>20h$ this gives $k+j\ge43$.

The [one-twelfth bound](mixed_twelfth.md) supplies the initial
rectangles, both series expansions and the finite trace tests.
The [second set of rectangles](mixed_double_change.md) uses odd
powers of the two primitive ratios to choose the pole orders
independently. These arguments use the two additional midpoint
roots of the full grid.

## Reproduction

Run all eleven checks from the repository root with standard Python
3.9 or later and assertions enabled. Each note gives the expected
output. All coefficient files are included.

~~~sh
python3 -B research/mixed-lines/mixed_changes.py
python3 -B research/mixed-lines/mixed_agreement.py
python3 -B research/mixed-lines/mixed_single_change.py
python3 -B research/mixed-lines/mixed_double_change.py
python3 -B research/mixed-lines/mixed_side.py
python3 -B research/mixed-lines/mixed_extension.py
python3 -B research/mixed-lines/mixed_diagonal.py
python3 -B research/mixed-lines/mixed_high_diagonal.py
python3 -B research/mixed-lines/mixed_side_tail.py
python3 -B research/mixed-lines/mixed_individual.py
python3 -B research/mixed-lines/mixed_twenty_one.py
~~~
