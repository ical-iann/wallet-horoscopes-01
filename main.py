"""Wallet Horoscopes for Next Week (u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969).

Program/v1 entry: writes one line, at most 20 words, forecasting next
week for a crypto wallet in horoscope form, to /output/entry.txt
(via MAKEFUN_OUTPUT_DIR). No network, deterministic.
"""

import os

LINE = "Next week, Mercury texts your wallet at 3am: the dip you bought has dipped again, but hope refreshes anyway."


def main() -> None:
    # Enforce the competition gate locally: 1-140 chars, one line, <=20 words.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words, max 20"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
