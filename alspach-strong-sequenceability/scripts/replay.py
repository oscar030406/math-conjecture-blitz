"""Check the stored certificates, the witnesses for the search gaps and the table of the direct search."""

from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]

for script, arguments in [
    ("check_tree", [str(ROOT / "certificates" / f"universal-{n}.json") for n in range(1, 8)]),
    ("binary_five_verify", []),
    ("lean_certificates", ["--check"]),
    ("check_search_gaps", []),
    ("brute_force_table", ["--check"]),
]:
    subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / f"{script}.py"), *arguments], check=True)
print("PASS")
