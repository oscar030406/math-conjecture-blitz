"""Compare the statement files with their recorded hashes, build the proofs and replay each theorem in Nanoda."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[2]
LEAN = ROOT / "fuglede-f2-9/lean/FugledeNine"
AUDIT = (
    ("RectangleStatement", "4ec4ed1f813407b09faa058b6e3876e5e19f980d3e33bed9ef426f68f00f674b",
     "walshRectangle", "WalshRectangleStatement"),
    ("MomentStatement", "7135a51ca6ef99c93195c537c0f6f33ad34b1d08c6996777aec21d701d42f7fc",
     "centeredMoment", "CenteredMomentStatement"),
    ("CodeStatement", "c1adc8ec4ddbc12ef7056c1f384ab0362e900a4831ea2d382ffcb21ae11fa873",
     "fourBitPacking", "FourBitPackingStatement"),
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
            elif "thm" in entry and names[entry["thm"]["name"]] == "FugledeNine." + theorem:
                actual = constants.get(entry["thm"]["type"])
    if actual != "FugledeNine." + statement:
        raise ValueError(f"The kernel export gives {theorem} the type {actual!r}.")


def main():
    for name, expected, _, _ in AUDIT:
        content = (LEAN / (name + ".lean")).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != expected:
            raise SystemExit(f"{name}.lean differs from the recorded text.")
    subprocess.run(["lake", "build", "FugledeNine"], cwd=ROOT, check=True)
    probe = "import FugledeNine\nopen FugledeNine\n" + "".join(
        f"example : {statement} := {theorem}\n#print axioms {theorem}\n"
        for _, _, theorem, statement in AUDIT
    )
    subprocess.run(["lake", "env", "lean", "--stdin"], cwd=ROOT, input=probe,
                   text=True, check=True)
    prefix = Path(subprocess.check_output(["lean", "--print-prefix"], cwd=ROOT, text=True).strip())
    suffix = ".exe" if os.name == "nt" else ""
    with tempfile.TemporaryDirectory(prefix="fuglede-proof-") as directory:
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
        for _, _, theorem, statement in AUDIT:
            print(f"Replaying FugledeNine.{theorem}", flush=True)
            with proof.open("wb") as output:
                subprocess.run(["lake", "env", str(prefix / "bin" / ("leanexport" + suffix)),
                                "FugledeNine", "--", f"FugledeNine.{theorem}"],
                               cwd=ROOT, stdout=output, check=True)
            check_export(proof, theorem, statement)
            subprocess.run([str(prefix / "bin" / ("nanoda_bin" + suffix)), str(config)],
                           cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
