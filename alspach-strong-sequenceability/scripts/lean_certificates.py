"""Write the JSON certificates as Lean modules in GroupSequencing/Certificates.

universal-k.json (Lemma 4.1): each state becomes an entry with its key (the mask
of its rows), its rows packed in base 2^k (each digit plus one), and its step.
Orderings and relabellings are packed in base 8 (each digit plus one). A table is
a balanced search tree by key. The tables for k <= 6 share one module. The table
for k = 7 is split into parts, and one module checks the parts one after another.

binary_five.json (all subsets of F_2^5): see binary_five().

Usage: python scripts/lean_certificates.py [--check]
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "lean" / "GroupSequencing" / "Certificates"
PART_SIZE = 850
B5_PART = 8
NAMESPACE = "namespace GroupSequencing.Small\n\nset_option maxRecDepth 20000\n\n"
FOOTER = "\nend GroupSequencing.Small\n"


def pack(digits, base):
    value = 0
    for digit in reversed(digits):
        value = value * base + digit + 1
    return value


def is_bit(k, a):
    return a != 0 and a & (a - 1) == 0 and a < 2 ** k


def cuts(k, interval, old):
    """The vector of `interval` minus the vector of `old` is ±e_i or e_i - e_j (as `Cuts`)."""
    u = interval ^ (interval & old)
    v = old ^ (old & interval)
    return (is_bit(k, u) and (v == 0 or is_bit(k, v))) or (u == 0 and is_bit(k, v))


def hints(k, order, rows):
    """Digit i*k + n (base 32) is one plus the index of the first row that excludes the
    interval of start i and length n, or 0 when the certificate branches on it."""
    value = 0
    for i in range(k):
        for n in range(1, k):
            if i + n <= k:
                mask = sum(1 << a for a in order[i:i + n])
                index = next((j for j, row in enumerate(rows) if cuts(k, mask, row)), None)
                if index is not None:
                    value += (index + 1) * 32 ** (i * k + n)
    return value


def entries(k):
    data = json.loads((ROOT / "certificates" / f"universal-{k}.json").read_text(encoding="utf-8"))
    result = []
    for key_hex, node in data["nodes"].items():
        key = int(key_hex, 16)
        rows = [r for r in range(2 ** k) if key >> r & 1]
        if "sum" in node:
            terms = ", ".join(f"({c}, {m})" for m, c in node["sum"])
            step = f".combo [{terms}]"
        else:
            branches = ", ".join(f"({int(i)}, {pack(p, 8)})" for i, p in node["rename"].items())
            step = (f".order {pack(node['order'], 8)} {hints(k, node['order'], rows)} "
                    f"[{branches}]")
        result.append((key, f"⟨{key}, {pack(rows, 2 ** k)}, {step}⟩"))
    result.sort()
    return result


def tree(items, lo, hi):
    if lo >= hi:
        return ".leaf"
    mid = (lo + hi) // 2
    return f"(.node {tree(items, lo, mid)} {items[mid][1]} {tree(items, mid + 1, hi)})"


def modules():
    """Return {module name: Lean source} for all generated modules."""
    out = {}
    header = "import GroupSequencing.SmallCheck\n\n" + NAMESPACE
    body = []
    for k in range(1, 7):
        items = entries(k)
        body.append(f"/-- The certificate for sets of {k} elements. -/\n"
                    f"def table{k} : Table :=\n  {tree(items, 0, len(items))}\n\n"
                    f"theorem table{k}_check : table{k}.check {k} = true := by decide +kernel\n")
    out["Tables"] = header + "\n".join(body) + FOOTER

    k = 7
    items = entries(k)
    parts = []

    def build(lo, hi):
        """Return the tree for items[lo:hi] and the terms of `all p` on it."""
        if hi - lo <= PART_SIZE:
            name = f"part{k}_{len(parts):02d}"
            parts.append(f"def {name} : Table :=\n  {tree(items, lo, hi)}\n")
            return name, [f"{name}.all p"]
        mid = (lo + hi) // 2
        left, left_all = build(lo, mid)
        right, right_all = build(mid + 1, hi)
        entry = items[mid][1]
        return f"(.node {left} {entry} {right})", left_all + [f"p {entry}"] + right_all

    top, top_all = build(0, len(items))
    terms = " &&\n      ".join(top_all)
    out[f"Table{k}"] = (header + "\n".join(parts) +
                        f"\n/-- The certificate for sets of {k} elements. -/\n"
                        f"def table{k} : Table :=\n  {top}\n\n"
                        f"set_option maxHeartbeats 0 in\n"
                        f"theorem table{k}_all (p : Entry → Bool) : table{k}.all p =\n"
                        f"    ({terms}) := by\n  simp only [table{k}, Table.all, Bool.and_assoc]\n" + FOOTER)
    # One module checks the parts one after another, so that the kernel needs the
    # memory of one part at a time (about 8 GB with Mathlib loaded).
    checks = "".join(f"theorem part{k}_{j:02d}_check : part{k}_{j:02d}.all (Entry.check {k} table{k}) = true"
                     " := by\n  decide +kernel\n\n" for j in range(len(parts)))
    lemmas = ", ".join(f"part{k}_{j:02d}_check" for j in range(len(parts)))
    out[f"Check{k}"] = (f"import GroupSequencing.Certificates.Table{k}\n\n" + NAMESPACE +
                        "set_option Elab.async false\n\n" + checks +
                        f"theorem table{k}_check : table{k}.check {k} = true := by\n"
                        f"  rw [Table.check, table{k}_all]\n"
                        f"  simp only [{lemmas}, Bool.true_and, Bool.and_true]\n"
                        "  decide +kernel\n" + FOOTER)
    out["BinaryFive"] = binary_five()
    return out


def binary_five():
    """The certificate binary_five.json as `BinaryFive.Check.Cert`. The extensions
    stored in layer n + 1 are attached to their parent representatives in layer n.
    Each layer is split into parts of B5_PART representatives, and the kernel
    checks the parts one after another."""
    layers = json.loads((ROOT / "certificates" / "binary_five.json").read_text(encoding="ascii"))
    exts = [[[] for _ in reps] for reps, _ in layers]
    for size in range(1, len(layers)):
        for parent, point, target, columns in layers[size][1]:
            exts[size - 1][parent].append((point, f"⟨{point}, {target}, {pack(columns, 64)}⟩"))
    defs, checks, layer_checks = [], [], []
    for n, (reps, _) in enumerate(layers):
        lean_reps = []
        for (points, order, complement), rep_exts in zip(reps, exts[n]):
            listed = ", ".join(text for _, text in sorted(rep_exts))
            lean_reps.append(f"⟨{sum(1 << p for p in points)}, {pack(order, 64)}, "
                             f"{pack(complement, 64)}, [{listed}]⟩")
        next_layer = f"layer{n + 1:02d}" if n + 1 < len(layers) else "[]"
        parts = []
        for j in range(0, len(lean_reps), B5_PART):
            name = f"layer{n:02d}_{j // B5_PART:02d}"
            parts.append(name)
            defs.append(f"def {name} : List Rep :=\n  [" + ",\n   ".join(lean_reps[j:j + B5_PART]) + "]\n")
            checks.append(f"theorem {name}_check : {name}.all (Rep.check {next_layer} {n}) = true := by\n"
                          "  decide +kernel\n")
        defs.append(f"def layer{n:02d} : List Rep := " + " ++ ".join(parts) + "\n")
        layer_checks.append(
            f"theorem layer{n:02d}_check : layer{n:02d}.all (Rep.check {next_layer} {n}) = true := by\n"
            f"  simp only [layer{n:02d}, {'List.all_append, ' if len(parts) > 1 else ''}"
            + ", ".join(f"{name}_check" for name in parts) + ", Bool.and_true]\n")
    names = [f"layer{n:02d}" for n in range(len(layers))]
    return ("import GroupSequencing.BinaryFiveCheck\n\nnamespace BinaryFive.Check\n\n"
            "set_option maxRecDepth 20000\n\nset_option Elab.async false\n\n"
            + "\n".join(defs)
            + "\n/-- The certificate for `𝔽₂⁵`: the representatives of sizes `0, …, 15`. -/\n"
            + "def cert : Cert := [" + ", ".join(names) + "]\n\n"
            + "\n".join(checks) + "\n" + "\n".join(layer_checks)
            + "\ntheorem cert_check : cert.check = true := by\n"
            + "  simp only [Cert.check, cert, layersOK, List.headD, Nat.reduceAdd, "
            + ", ".join(f"{name}_check" for name in names) + ", Bool.and_true]\n"
            + "  all_goals decide +kernel\n"
            + "\nend BinaryFive.Check\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="compare the generated modules with the files instead of writing them")
    args = parser.parse_args()
    expected = modules()
    if args.check:
        present = {path.stem for path in OUT.glob("*.lean")}
        stale = [name for name, text in expected.items()
                 if not (OUT / f"{name}.lean").is_file()
                 or (OUT / f"{name}.lean").read_text(encoding="utf-8") != text]
        if stale or present != set(expected):
            raise SystemExit(f"Lean certificate modules differ from the JSON certificates: "
                             f"{sorted(stale) or sorted(present ^ set(expected))}")
        print(f"PASS: {len(expected)} Lean certificate modules match the JSON certificates.")
        return
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.lean"):
        old.unlink()
    for name, text in expected.items():
        (OUT / f"{name}.lean").write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {len(expected)} modules to {OUT}")


if __name__ == "__main__":
    main()
