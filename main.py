import os

# Midpoint of the flush low and the realized price.

TEXT = (
    "$51,135 at 21:00 WIB 5 Dec 2026: "
    "(49,369 flush low + 52,900 realized price)/2. "
    "$715.6M ETF outflows cap it below realized; "
    "$1.44B liquidations plus -6k payrolls vs +86k expected "
    "fuel short-covering halfway. "
    "Wrong below $49,369 toward $48,837."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
