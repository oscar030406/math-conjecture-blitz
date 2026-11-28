"""Replay all data certificates and explicit examples with standard Python."""

import argparse
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source", type=Path, help="also exercise the original Zenodo Python file (needs NumPy)")
args = parser.parse_args()
source_args = ["--source", str(args.source.resolve())] if args.source else []

for script, arguments in [
    ("check_tree", [str(ROOT / "certificates" / f"universal-{n}.json") for n in range(1, 8)]),
    ("binary_five_verify", []),
    ("lean_certificates", ["--check"]),
    ("coset_paths", []),
    ("audit_source", ["--examples", "--cross-check", "--from-size", "3", "--through-size", "10",
                      "--depth", "6", *source_args]),
    ("audit_table", ["--check"]),
    ("brute_force_table", ["--check"]),
]:
    subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / f"{script}.py"), *arguments], check=True)
print("PASS: universal trees, binary group, Lean certificate modules, coset construction, source-audit examples, audit table, search table.")
