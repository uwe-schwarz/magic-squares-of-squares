"""Check the mixed side bound through slope 41 with no upper diagonal slope."""

import json
from pathlib import Path

from mixed_common import root
from mixed_double_change import cost, expanded
from mixed_high_diagonal import check, finite


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    source = Path(__file__).with_name("mixed_side_tail.json")
    data = json.loads(source.read_text(encoding="ascii"))[0]
    assert data[:7] == [1, 0, 23, 39, 18, 0, 5]
    check(data)
    rows = data[-1]

    # The new slope can lower the order by at most 2*3 over the side.
    assert max(l for row in rows for _, l, *_ in expanded(row, False)) == 3
    bound = max(sum(cost(tuple(col)) * abs(c) for *col, c in row) for row in rows)
    assert bound < 2**279

    # A^12 B^18 <= bound, with A >= 7 and B >= 17.
    a = root(bound // 17**18, 12)
    b = root(bound // 7**12, 18)
    product = root(bound // 17**6, 12)
    print("Side, diagonal, product bounds", a, b, product)
    finite([(1, 0, 39, 41, a, b, product)])


if __name__ == "__main__":
    main()
