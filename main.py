"""Write the spreadsheet formula entry to entry.txt."""
import os
from pathlib import Path

TEXT = """=ARRAYFORMULA(IF(A2:A="","",SUMIF(A2:A,A2:A,B2:B)))

Example (names in A, amounts in B, formula pasted once in C2):
A | B | C
Ana | 90 | 150
Ana | 60 | 150
Ben | 80 | 80
Cleo | 150 | 150

How it works: ARRAYFORMULA spreads one formula down the whole column. For each row, SUMIF scans all of column A, finds rows sharing that row's name, and totals their B values. The IF guard leaves C blank when A is blank. Paste it in C2 only; retyping it below causes an expansion error.

When to use it: when you need a total for every repeated name, such as hours per person, with no sorting first.

Error checklist:
- Range drift: all ranges must start at row 2; a shifted B range pairs names with wrong amounts.
- Blank rows: the IF guard handles them, but never type a stray total inside column C.
- Numbers as text: quoted or apostrophe-led amounts add as zero; convert them to real numbers.
- Locale separators: where your locale uses semicolons, swap the formula's commas for semicolons."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
