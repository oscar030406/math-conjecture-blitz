"""Write Table 2 of the write-up (English and Chinese) from certificates/source-audit.txt.

With --check, compare the generated text with docs/audit-table.tex and
docs/audit-table-zh.tex instead, and fail if a file differs.
"""

import argparse
import ast
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
HEADERS = {
    "audit-table.tex": ("general family", "zero-sum family", "states", "closed", "not integral", "all"),
    "audit-table-zh.tex": ("一般族", "零和族", "状态", "封闭", "非整数", "合计"),
}
MODES = ("nonzero", "zero")


def read_log(path):
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"n=(\d+) mode=(\w+): (\{.*\}), queue=(\d+)", line)
        if match:
            counts = ast.literal_eval(match[3])
            rows.setdefault(int(match[1]), {})[match[2]] = (
                counts["nodes"], counts["rational terminals"],
                counts.get("first rational certificate not integral", 0))
    return rows


def number(x):
    return f"{x:,}".replace(",", "{,}")


def tables(rows):
    body = [f"{n} & " + " & ".join(number(v) for mode in MODES for v in rows[n][mode]) + r"\\"
            for n in sorted(rows)]
    totals = [sum(rows[n][mode][i] for n in rows) for mode in MODES for i in range(3)]
    for name, (general, zero, states, closed, nonint, total) in HEADERS.items():
        lines = [
            "% The numbers come from certificates/source-audit.txt.",
            r"\begin{tabular}{r rrr rrr}",
            r"\toprule",
            rf" & \multicolumn{{3}}{{c}}{{{general}}} & \multicolumn{{3}}{{c}}{{{zero}}}\\",
            r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}",
            rf"$k$ & {states} & {closed} & {nonint} & {states} & {closed} & {nonint}\\",
            r"\midrule",
            *body,
            r"\midrule",
            f"{total} & " + " & ".join(number(v) for v in totals) + r"\\",
            r"\bottomrule",
            r"\end{tabular}",
        ]
        yield name, "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare instead of writing")
    args = parser.parse_args()
    rows = read_log(ROOT / "certificates" / "source-audit.txt")
    for name, text in tables(rows):
        path = ROOT / "docs" / name
        if args.check:
            if path.read_bytes().replace(b"\r\n", b"\n") != text.encode("utf-8"):
                sys.exit(f"{path} does not match certificates/source-audit.txt")
            print(f"{name} matches certificates/source-audit.txt")
        else:
            path.write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote {path}")


if __name__ == "__main__":
    main()
