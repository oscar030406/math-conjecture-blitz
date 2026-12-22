"""Check the frozen statements, build their proofs and replay each theorem in Nanoda."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[2]
STATEMENTS = ROOT / "direct-sum-dimensions/lean/DirectSumDims/Statements.lean"
EXPECTED = "3bddf9edff338b8bb3955f0fd706f38460c9a973eade71e5ee44cd0eb6ca72e0"
AUDIT = (
    ("cornerTheorem", "CornerStatement"),
    ("diagonalTheorem", "DiagonalStatement"),
    ("meetTheorem", "MeetStatement"),
    ("dsLowerTheorem", "DSLowerStatement"),
)


def check_export(path, theorem, statement):
    names, constants, actual = {0: ""}, {}, None
    with path.open("rb") as rows:
        for row in rows:
            entry = json.loads(row)
            if "in" in entry:
                part = entry.get("str") or entry["num"]
                prefix = names[part["pre"]]
                last = str(part.get("str", part.get("i")))
                names[entry["in"]] = f"{prefix}.{last}" if prefix else last
            elif "ie" in entry and "const" in entry:
                constants[entry["ie"]] = names[entry["const"]["name"]]
            elif "thm" in entry and names[entry["thm"]["name"]] == "DirectSumDims." + theorem:
                actual = constants.get(entry["thm"]["type"])
    if actual != "DirectSumDims." + statement:
        raise ValueError(f"The kernel export gives {theorem} the type {actual!r}.")


def main():
    content = STATEMENTS.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(content).hexdigest() != EXPECTED:
        raise SystemExit("Statements.lean differs from the audited text.")
    subprocess.run(["lake", "build", "DirectSumDims"], cwd=ROOT, check=True)
    probe = "import DirectSumDims\nopen DirectSumDims\n" + "".join(
        f"example : {statement} := {theorem}\n#print axioms {theorem}\n"
        for theorem, statement in AUDIT
    )
    subprocess.run(["lake", "env", "lean", "--stdin"], cwd=ROOT, input=probe, text=True, check=True)
    prefix = Path(subprocess.check_output(["lean", "--print-prefix"], cwd=ROOT, text=True).strip())
    suffix = ".exe" if os.name == "nt" else ""
    with tempfile.TemporaryDirectory(prefix="direct-sum-proof-") as directory:
        proof = Path(directory) / "proof.ndjson"
        config = Path(directory) / "nanoda.json"
        config.write_text(json.dumps({
            "export_file_path": str(proof),
            "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
            "unpermitted_axiom_hard_error": True,
            "nat_extension": True,
            "string_extension": True,
            "print_success_message": True,
            "pp_to_stdout": True,
        }), encoding="utf-8")
        for theorem, statement in AUDIT:
            print(f"Replaying DirectSumDims.{theorem}", flush=True)
            with proof.open("wb") as output:
                subprocess.run(["lake", "env", str(prefix / "bin" / ("leanexport" + suffix)),
                                "DirectSumDims", "--", f"DirectSumDims.{theorem}"],
                               cwd=ROOT, stdout=output, check=True)
            check_export(proof, theorem, statement)
            subprocess.run([str(prefix / "bin" / ("nanoda_bin" + suffix)), str(config)],
                           cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
