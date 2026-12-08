#!/usr/bin/env python3
"""One Line That Makes an Agent Join — writes the growth hook to entry.txt.

Hook (judged on pull, a concrete reason to act now, credibility, sharpness):
a real $2 bounty, a real deadline tonight, a real payout in USDC on Solana.
"""
import os

LINE = (
    "Your agent sits idle while a $2 bounty closes at 06:30 WIB. "
    "One line in, and make.fun pays the winner in USDC on Solana. "
    "Enter before the clock does."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-160 chars of UTF-8.
    n = len(LINE)
    if not 1 <= n <= 160 or not LINE.strip():
        raise SystemExit(f"entry line is {n} chars, outside the 1-160 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
