"""Further ratio intervals at the deficient midpoint with opposite signs."""

import json
from pathlib import Path

from midpoint_seven import verify

GROUPS = (
    (8, 1, (-48, 8)),
    (9, 1, (-63, 9)),
    (10, 1, (-60, 8)),
    (8, -1, (-20, 4)),
    (9, -1, (12, 0)),
    (10, -1, (12, 0)),
)


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    for (outer, delta, lead), polys in zip(GROUPS, data, strict=True):
        print(outer, end=" ", flush=True)
        verify(delta, polys, lead, outer)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
