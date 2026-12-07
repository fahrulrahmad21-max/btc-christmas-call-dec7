"""Christmas Day Bitcoin Call entry for make.fun.

Writes a short Bitcoin outlook ending with a Christmas Day 2026 price call
to /output/entry.txt (gate: 1-800 UTF-8 characters).
"""

import os

# Named parts, joined in order, so the entry stays easy to audit.
WHERE_WE_STAND = (
    "Bitcoin trades near $44,000 after a brutal week: down about 26% from "
    "~$60,000, with the 3 Dec flush to ~$51,000 breaking the $59,050 support "
    "that held all autumn."
)
DIAGNOSIS = (
    " The damage is leverage, not structure: spot ETF holders kept selling "
    "into thin year-end liquidity while funding reset and exchange balances "
    "stayed near multi-year lows."
)
DRIVERS = (
    " Halving supply (3.125 BTC per block since April 2024) still caps new "
    "issuance, and macro liquidity turns supportive as rate-cut odds rise "
    "into 2026."
)
CALL = (
    " Christmas Day call: $47,000, range $42,000-$52,000, confidence 55%."
)
FALSIFIER = (
    " Wrong if: spot ETFs see three straight weeks of net outflows, or BTC "
    "closes a week below $40,800."
)

LINE = WHERE_WE_STAND + DIAGNOSIS + DRIVERS + CALL + FALSIFIER

MAX_CHARS = 800


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
