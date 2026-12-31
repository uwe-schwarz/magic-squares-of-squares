"""Check the common-side and common-diagonal Laurent certificates, Python 3.9+."""

from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
diagonal = run_path(str(HERE / "diagonal-twentieths.py"))
side = run_path(str(HERE / "side-twentieths.py"))
LOW = 19
HIGH = 63


def terms(case, signs, m, b, rows):
    """Recover each conjugate pair once and check the two local signs."""
    seen = set()
    for row in rows:
        word, index, *entries = row.split()
        word = "" if word == "-" else word
        if word != "".join(c for c in "1234" if c in word) or not entries:
            raise ValueError("malformed radical product")
        if sum(signs[int(c)-1] == "-" for c in word) % 2:
            raise ValueError("different signs at the two places")
        if case == "A" and sum(c in "124" for c in word) % 2:
            raise ValueError("uncancelled local square root of minus one")
        flip = "1" if case == "A" else "13"
        sign = (-1)**sum(c in flip for c in word)
        i, h = int(index), len(word)
        for j, value in enumerate(map(int, entries)):
            if not value:
                continue
            r, s = 2*m-h-i, 2*b-h-j
            if min(i, j, r, s) < 0 or (i, j) > (r, s) or (word, i, j) in seen:
                raise ValueError("invalid or duplicate reflection")
            seen.add((word, i, j))
            yield word, i, j, value
            if (i, j) != (r, s):
                yield word, r, s, sign*value
            elif sign < 0:
                raise ValueError("anti-invariant fixed term")


def verify(case, signs, m, b, gain, rows):
    if min(m, b, gain) < 1:
        raise ValueError("nonpositive parameter")
    limits = tuple(m + gain + max(LOW*(b-j), HIGH*(b-j))
                   for j in range(b + (m+gain+LOW-1)//LOW))
    parity, bound, total = 0, 0, {}
    for word, i, j, value in terms(case, signs, m, b, rows):
        if not word:
            parity += value
        if case == "A":
            series = diagonal["root_series"](word, limits)
            scale = value * 4**i
        else:
            series = side["series"](case, word, limits)
            scale = value * 8**i
        for (r, s), coeff in series.items():
            u, v = i+r, j+s
            if v < len(limits) and u < limits[v]:
                total[u, v] = total.get((u, v), 0) + scale*coeff
        h = len(word)
        a, c = 2*(i-m)+h, 2*(j-b)+h
        real = 10**abs(a) * (6 if case == "A" else 10)**abs(a-c)
        bound += abs(value) * 4**h * (1 + isqrt(real-1))

    if parity % 2 == 0 or any(total.values()):
        raise ArithmeticError("parity or coefficient failure")
    if bound >= (1_000_000 if case == "A" else 20_000)**(2*gain):
        raise ArithmeticError("real bound too large")
    return bound


def main():
    expected = {(case, "".join(s)) for case in "ADS" for s in product("+-", repeat=4)
                if s[0] != s[1] and (case != "A" or s[0] == "+")}
    data = Path(__file__).with_suffix(".txt").read_text(encoding="ascii")
    for block in data.strip().split("\n\n"):
        header, *rows = block.splitlines()
        case, signs, m, b, gain = header.split()
        expected.remove((case, signs))
        bound = verify(case, signs, int(m), int(b), int(gain), rows)
        print(header, bound)
    if expected:
        raise ArithmeticError("missing cases")
    print("All 20 sign cases verified on", LOW, HIGH)


if __name__ == "__main__":
    main()
