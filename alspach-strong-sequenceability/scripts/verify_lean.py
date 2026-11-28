"""Build the Lean library GroupSequencing and replay its main theorems in Nanoda.

The script first checks that its statement files are the audited statements.
It then checks in each kernel export that the theorem proves exactly its statement.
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
LIBRARY = "GroupSequencing"
# SHA-256 of each statement file with LF line endings. Change a value only after a
# new audit of that statement against the write-up.
STATEMENTS = {
    "GroupSequencing/OppositeIntersectionsStatement.lean":
        "db862919549febf9eaabd5cfd6c1eb6663331f7507d63a30e680a7d3c2dee9aa",
    "GroupSequencing/ReflectionHeightStatement.lean":
        "6f00c9d2c20a88875d27ec5de3f34e4b70c755f189318f2820513031bfe65a6f",
    "GroupSequencing/PairExchangeStatement.lean":
        "0634f469489427b571e94924386e2f453a1962b4fa53fa677466204d0fbea61d",
    "GroupSequencing/ReflectedPathStatement.lean":
        "1449975fe650086f0827b41c4f7baff47bedbd5840ef6f1bd3faa8ab4bc398f7",
    "GroupSequencing/ScalarPolygonStatement.lean":
        "b402a2ddabc6513a4cfb7cdf3e030c5f3e6fc7cfdc250917d14c234846be5a55",
    "GroupSequencing/TwoSubsetStatement.lean":
        "6b4278d6857bfcc87fbe92e0134018eef37b889c17a1b93c91218515ec80f458",
    "GroupSequencing/AvoidVertexStatement.lean":
        "d79146a65cfc951db50018c57f910308ab3edc92dc5519acc8f27939a8e4f5b0",
    "GroupSequencing/FiberAssignmentStatement.lean":
        "f7295a5f85b082f7952dbf608902cb79ab2d4baa189959a8bb72195616793c07",
    "GroupSequencing/BinaryLiftStatement.lean":
        "00ff1dc2b8fbd0ab74b0dac7ae3f3692baf02148fcb678fa311f5896d49f22c0",
    "GroupSequencing/BinaryIntervalBoundStatement.lean":
        "a568d2e4da406fbd1b8a9f2cee51bf8bfafa68b940c45b2e38df6105aedf18ba",
    "GroupSequencing/RotationStatement.lean":
        "2bfa08332f68e27d48495bf94c9f4a914a30afc0933826324f2058139652c469",
    "GroupSequencing/KernelBlocksStatement.lean":
        "11d4cfef14de1c5fc77e650f57fd784eb6998af27e8805ddf08f7c4f8eed69de",
    "GroupSequencing/WeaveStatement.lean":
        "37b49ef07d6308ea682de992627e336708ef3f993a6ac7108aba0a46df7db61f",
    "GroupSequencing/CosetStatement.lean":
        "111b3da1f26c6cc1c746b85ea67af91d69da5f3d6c99a9a281ec257d6c9cca55",
    "GroupSequencing/CosetShortCheckStatement.lean":
        "40a2fe14ccd7398a8e2f247684703744f7f54b6a9ee011c95408b7eafa4d76ce",
    "GroupSequencing/AppendPrefixStatement.lean":
        "077592fc2cce5038599124a9bfe4acd7db1237cdcbbfe60307110963fb622736",
    "GroupSequencing/LocalPrefixesStatement.lean":
        "1737bf927a6176f5b564a4256c0630637b7cf2cb88d1e5dc58dfdee88ed25ff0",
    "GroupSequencing/BinaryFiveStatement.lean":
        "f1b48804195667c01f3b96e8b49a49b9f381784b71b6f12b628a0e92488d442f",
}
# Each theorem must have exactly the named statement as its type.
THEOREMS = (
    ("GroupSequencing.OppositeIntersections", "GroupSequencing.oppositeIntersections",
     "GroupSequencing.OppositeIntersectionsStatement"),
    ("GroupSequencing.ReflectionHeight", "GroupSequencing.reflectionHeight",
     "GroupSequencing.ReflectionHeightStatement"),
    ("GroupSequencing.PairExchange", "GroupSequencing.pairExchange",
     "GroupSequencing.PairExchangeStatement"),
    ("GroupSequencing.ReflectedPath", "GroupSequencing.reflectedPath",
     "GroupSequencing.ReflectedPathStatement"),
    ("GroupSequencing.ScalarPolygon", "GroupSequencing.scalarPolygon",
     "GroupSequencing.ScalarPolygonStatement"),
    ("GroupSequencing.TwoSubset", "GroupSequencing.twoSubset",
     "GroupSequencing.TwoSubsetStatement"),
    ("GroupSequencing.AvoidVertex", "GroupSequencing.avoidVertex",
     "GroupSequencing.AvoidVertexStatement"),
    ("GroupSequencing.FiberAssignment", "GroupSequencing.fiberAssignment",
     "GroupSequencing.FiberAssignmentStatement"),
    ("GroupSequencing.BinaryLift", "GroupSequencing.BinaryLift.disjointEdges",
     "GroupSequencing.BinaryLift.DisjointEdgesStatement"),
    ("GroupSequencing.BinaryLift", "GroupSequencing.BinaryLift.fiberPair",
     "GroupSequencing.BinaryLift.FiberPairStatement"),
    ("GroupSequencing.BinaryIntervalBound",
     "GroupSequencing.BinaryIntervalBound.binaryIntervalBound",
     "GroupSequencing.BinaryIntervalBound.BinaryIntervalBoundStatement"),
    ("GroupSequencing.Rotation", "GroupSequencing.deleteAtCut",
     "GroupSequencing.DeleteAtCutStatement"),
    ("GroupSequencing.Coset", "GroupSequencing.cosetSequencing",
     "GroupSequencing.CosetStatement"),
    ("GroupSequencing.CosetShortCheck", "GroupSequencing.cosetShortCheck",
     "GroupSequencing.CosetShortCheckStatement"),
    ("GroupSequencing.AppendPrefix", "GroupSequencing.appendDistinctPrefixSums",
     "GroupSequencing.AppendPrefixStatement"),
    ("GroupSequencing.LocalPrefixes", "GroupSequencing.card_reachablePrefixes",
     "GroupSequencing.LocalPrefixesStatement"),
    ("GroupSequencing.BinaryFive", "BinaryFive.sequenceableByExtensions",
     "BinaryFive.SequenceableByExtensionsStatement"),
)


def check_statements():
    for name, expected in STATEMENTS.items():
        text = (LEAN / name).read_bytes().replace(b"\r\n", b"\n")
        digest = hashlib.sha256(text).hexdigest()
        if digest != expected:
            raise SystemExit(f"{name} differs from the audited statement (sha256 {digest})")


def confirm_export(proof, theorem_name, statement):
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
            elif "thm" in entry and names.get(entry["thm"]["name"]) == theorem_name:
                theorem = entry["thm"]
    if theorem is None:
        raise RuntimeError(f"The export does not contain the theorem {theorem_name}")
    if theorem["type"] not in consts or names[consts[theorem["type"]]] != statement:
        raise RuntimeError(f"{theorem_name} does not have the type {statement}")


def check(fetch_cache):
    check_statements()
    if fetch_cache:
        imports = {module for source in LEAN.rglob("*.lean")
                   for module in re.findall(r"^import (Mathlib[.\w]+)$",
                                            source.read_text(encoding="utf-8"), re.MULTILINE)}
        subprocess.run(["lake", "exe", "cache", "get", *sorted(imports)], cwd=ROOT, check=True)
    subprocess.run(["lake", "build", LIBRARY], cwd=ROOT, check=True)
    toolchain = Path(subprocess.check_output(["lean", "--print-prefix"], cwd=ROOT, text=True).strip())
    suffix = ".exe" if os.name == "nt" else ""
    exporter = toolchain / "bin" / ("leanexport" + suffix)
    checker = toolchain / "bin" / ("nanoda_bin" + suffix)
    with tempfile.TemporaryDirectory(prefix="group-sequencing-proof-") as temp:
        for module, theorem, statement in THEOREMS:
            proof = Path(temp) / f"{module}.ndjson"
            config = Path(temp) / f"{module}.json"
            with proof.open("wb") as output:
                subprocess.run(["lake", "env", str(exporter), module, "--", theorem],
                               cwd=ROOT, stdout=output, check=True)
            confirm_export(proof, theorem, statement)
            config.write_text(json.dumps({
                "export_file_path": str(proof),
                "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
                "unpermitted_axiom_hard_error": True,
                "nat_extension": True,
                "string_extension": True,
                "print_success_message": True,
                "pp_to_stdout": True,
            }), encoding="utf-8")
            print("Checking", theorem, "with Nanoda", flush=True)
            subprocess.run([str(checker), str(config)], cwd=ROOT, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", action="store_true",
                        help="fetch compiled Mathlib dependencies before building")
    check(parser.parse_args().cache)
