"""Write the spreadsheet-formula entry text to the output directory.

The grader runs this file with no OUTPUT_DIR set, so the entry lands at
/output/entry.txt. For a local check, OUTPUT_DIR redirects that write to a
scratch folder instead, leaving the entry text itself unchanged.
"""

import os

ENTRY = """Find missing invoice numbers in a sequence (Excel 365)
Formula: =IFERROR(LET(s,SEQUENCE(MAX(A2:A5)-MIN(A2:A5)+1,1,MIN(A2:A5)),FILTER(s,ISNA(MATCH(s,A2:A5,0)))),"No gaps")
Example — A2:A5 invoice numbers: 101, 102, 104, 107.
Returns (spills down): 103, 105, 106 — the skipped numbers. If none are missing it returns: No gaps.
When to reach for it: auditing invoice, cheque or ticket numbers for gaps that may mean a deleted or unrecorded document, instead of eyeballing hundreds of rows.
Error checklist:
- Plain numbers only: IDs like INV-101 are text; MAX/MIN ignore text and the sequence breaks.
- Numbers stored as text are ignored too — convert them to real numbers first or gaps come out wrong.
- Duplicates are harmless; they never create false gaps.
- One typo like 100000 makes SEQUENCE spill a huge range — sanity-check MAX before trusting giant output.
- Widen A2:A5 to your full list in all three places, or rows outside it count as missing."""


def main():
    # No trailing newline: the gate counts characters, so ship the text bare.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
