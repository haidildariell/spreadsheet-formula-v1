#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour - make.fun entry."""
import os

ENTRY = """Catch the double-payment before it leaves twice

Paste in D2, fill down (Sheets + Excel). A=Vendor B=Amount C=Date:
=IF(COUNTIFS($A$2:$A$401,A2,$B$2:$B$401,B2,$C$2:$C$401,C2)>1,"⚠ DOUBLE-PAY?","")

Vendor       Amount Date       D
Acme Print   4850   2026-12-02 ⚠ DOUBLE-PAY?
Acme Print   4850   2026-12-02 ⚠ DOUBLE-PAY?
Beta Office  320    2026-12-03
Acme Print   4850   2026-12-09

Row 4: same vendor + $4,850, different date = legit weekly bill, left alone. Only the true twin flags.

Use it before the weekly AP payment run: eyeballing 400 AP rows takes ~1 hour; this takes 2 minutes, and one caught $4,850 beats the hour saved.

Error checklist:
- Text "4,850" ≠ 4850 and text dates ≠ real dates: format B as Number, C as Date.
- Keep the $ signs or ranges slide; "Acme Print " ≠ "Acme Print": TRIM A first.
- A flagged pair may be a legit same-day split: check invoice numbers first.

The cheapest audit runs before the money leaves."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    try:
        print(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
