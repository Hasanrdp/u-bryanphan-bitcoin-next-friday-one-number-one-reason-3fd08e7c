#!/usr/bin/env python3
"""Write the one-line Bitcoin price call for next Friday.

Spot sat near $47,700 on the Sunday this entry was built, in thin
weekend trade. Next Friday is the quarterly options expiry, the one
dated catalyst in the week: open interest clusters around round
strikes, max pain sits just above spot, and dealers hedging that book
pull price toward the strike instead of chasing a breakout through
holiday-thin books. So the call is a pin, slightly higher, at one
exact figure a reader can check against Friday's print.
"""
import hashlib
import os

LINE = (
    "Bitcoin prints $48,250 next Friday — quarterly expiry max pain "
    "sits there, and dealers hedging that strike will drag thin "
    "holiday spot to it."
)
EXPECTED_BYTES = 143
EXPECTED_SHA256 = "99753ec5cc4c4c681ef7c1b186e15468825db1b1d3ca8cc32355d906c8264d26"


def main():
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(LINE)


if __name__ == "__main__":
    main()
