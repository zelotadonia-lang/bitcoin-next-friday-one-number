"""Bitcoin Next Friday: one number, one reason.

Spot sat near $46,900 on 14 Dec 2026 after a 26% monthly slide. The
18 Dec options expiry carries about $1.56B on Deribit with max pain at
$51,000, so dealer hedging bids price up toward that strike. The
$50,000 level is where break-even buyers from the slide are waiting to
sell, which is why the call stops $150 short of it instead of pinning
at max pain.
"""

import os

ENTRY = (
    "$49,850 next Friday: expiry hedging toward $51,000 max pain is "
    "the bid; the $50,000 break-even wall is why it stops short."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
