"""Build the all-size theorem and replay its full dependency closure in Nanoda.

The script first checks that StackStatement.lean is the audited statement. It then
checks in the kernel export that the theorem proves exactly that statement.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


# The Lake project sits at the repository root; this conjecture keeps its sources in ../lean.
ROOT = Path(__file__).resolve().parents[2]
LEAN = Path(__file__).resolve().parents[1] / "lean"
MODULE = "StackConjectureOne"
THEOREM = "CyclicStack.ConjectureOne.zhan_bie_conjecture_one"
STATEMENT = "CyclicStack.StackMachine.conjectureOne"
# SHA-256 of StackStatement.lean with LF line endings. Change it only after a new
# audit of the statement against the paper.
STATEMENT_SHA256 = "7006164fcab78b2b33efdf4b265c3f51325c6c5e8f1df3ac6306f32e262f3a9e"


def check_statement():
    text = (LEAN / "StackStatement.lean").read_bytes().replace(b"\r\n", b"\n")
    digest = hashlib.sha256(text).hexdigest()
    if digest != STATEMENT_SHA256:
        raise SystemExit(f"StackStatement.lean differs from the audited statement (sha256 {digest})")


def confirm_export(proof):
    names, consts, theorem = {0: ""}, {}, None
    with proof.open("rb") as rows:
        for row in rows:
            entry = json.loads(row)
            if "in" in entry:
                # A name component is a string or, for private names, a number.
                part = entry.get("str") or entry["num"]
                pre, last = names[part["pre"]], str(part.get("str", part.get("i")))
                names[entry["in"]] = f"{pre}.{last}" if pre else last
            elif "ie" in entry and "const" in entry:
                consts[entry["ie"]] = entry["const"]["name"]
            elif "thm" in entry and names.get(entry["thm"]["name"]) == THEOREM:
                theorem = entry["thm"]
    if theorem is None:
        raise RuntimeError(f"The export does not contain the theorem {THEOREM}")
    if theorem["type"] not in consts or names[consts[theorem["type"]]] != STATEMENT:
        raise RuntimeError(f"{THEOREM} does not have the type {STATEMENT}")


def check(fetch_cache):
    check_statement()
    if fetch_cache:
        imports = {module for source in LEAN.glob("Stack*.lean")
                   for module in re.findall(r"^import (Mathlib[.\w]+)$",
                                            source.read_text(encoding="utf-8"), re.MULTILINE)}
        subprocess.run(["lake", "exe", "cache", "get", *sorted(imports)], cwd=ROOT, check=True)
    subprocess.run(["lake", "build", MODULE], cwd=ROOT, check=True)
    toolchain = Path(subprocess.check_output(["lean", "--print-prefix"], cwd=ROOT, text=True).strip())
    suffix = ".exe" if os.name == "nt" else ""
    exporter = toolchain / "bin" / ("leanexport" + suffix)
    checker = toolchain / "bin" / ("nanoda_bin" + suffix)
    with tempfile.TemporaryDirectory(prefix="cyclic-stack-proof-") as temp:
        proof = Path(temp) / "theorem.ndjson"
        config = Path(temp) / "checker.json"
        with proof.open("wb") as output:
            subprocess.run(["lake", "env", str(exporter), MODULE, "--", THEOREM],
                           cwd=ROOT, stdout=output, check=True)
        confirm_export(proof)
        config.write_text(json.dumps({
            "export_file_path": str(proof),
            "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
            "unpermitted_axiom_hard_error": True,
            "nat_extension": True,
            "string_extension": True,
            "print_success_message": True,
            "pp_to_stdout": True,
        }), encoding="utf-8")
        print("Checking", THEOREM, "with Nanoda", flush=True)
        subprocess.run([str(checker), str(config)], cwd=ROOT, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", action="store_true",
                        help="fetch compiled Mathlib dependencies before building")
    check(parser.parse_args().cache)
