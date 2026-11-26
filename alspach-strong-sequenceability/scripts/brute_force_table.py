"""Write Table 1 of the write-up (English and Chinese) from certificates/brute-force.txt.

The log is the output of scripts/brute_force_abelian.cpp for all 55 groups.
With --check, compare the generated text with docs/brute-force-table.tex and
docs/brute-force-table-zh.tex instead, and fail if a file differs.
"""

import argparse
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
HEADERS = {
    "brute-force-table.tex": ("group", "subsets", "retried", "most steps", "seconds", "all 55 groups"),
    "brute-force-table-zh.tex": ("群", "子集数", "重试", "最多步数", "秒", "全部 55 个群"),
}
LINE = re.compile(r"(\S+) +n= *(\d+) subsets=(\d+) sequenced=(\d+) failures=0 retried=(\d+) max_nodes=(\d+) "
                  r"nodes=\d+ hard21=\d+ hard21\+=\d+ seconds=([\d.]+) ok")


def read_log(path):
    rows = [LINE.fullmatch(line) for line in path.read_text(encoding="utf-8").splitlines()]
    rows = [m for m in rows if m]
    if len(rows) != 55 or any(m[3] != m[4] for m in rows):
        sys.exit(f"{path} does not hold 55 groups with every subset sequenced")
    return rows


def number(x):
    return f"{int(x):,}".replace(",", "{,}")


def group_name(name):
    factors = [int(d) for d in name[1:].split("xZ")]
    parts = []
    for d in sorted(set(factors)):
        e = factors.count(d)
        parts.append(rf"\Z_{{{d}}}" + (f"^{e}" if e > 1 else ""))
    return "$" + r"\times".join(parts) + "$"


def tables(rows):
    body = [f"{group_name(m[1])} & {number(m[3])} & {number(m[5])} & {number(m[6])} & {m[7]}" + r"\\"
            for m in rows if int(m[2]) >= 22]
    totals = (sum(int(m[3]) for m in rows), sum(int(m[5]) for m in rows), max(int(m[6]) for m in rows),
              sum(float(m[7]) for m in rows))
    for name, (group, subsets, retried, steps, seconds, total) in HEADERS.items():
        lines = [
            "% The numbers come from certificates/brute-force.txt.",
            r"\begin{tabular}{l rrrr}",
            r"\toprule",
            rf"{group} & {subsets} & {retried} & {steps} & {seconds}\\",
            r"\midrule",
            *body,
            r"\midrule",
            f"{total} & {number(totals[0])} & {number(totals[1])} & {number(totals[2])} & {totals[3]:.1f}" + r"\\",
            r"\bottomrule",
            r"\end{tabular}",
        ]
        yield name, "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare instead of writing")
    args = parser.parse_args()
    rows = read_log(ROOT / "certificates" / "brute-force.txt")
    for name, text in tables(rows):
        path = ROOT / "docs" / name
        if args.check:
            if path.read_bytes().replace(b"\r\n", b"\n") != text.encode("utf-8"):
                sys.exit(f"{path} does not match certificates/brute-force.txt")
            print(f"{name} matches certificates/brute-force.txt")
        else:
            path.write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote {path}")


if __name__ == "__main__":
    main()
