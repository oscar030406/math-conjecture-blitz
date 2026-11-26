import Mathlib.Data.List.Permutation
import Mathlib.Combinatorics.Enumerative.Schroder

/-! The statement of Zhan–Bie Conjecture 1, *Cyclic-Pattern-Avoiding Stacks*,
INTEGERS 26 (2026), A15, page 11, and nothing else. `verify_lean.py` rejects any
change to this file. Lists store stack entries from top to bottom. The labels
may be any distinct natural numbers, including zero. -/

namespace CyclicStack

/-- The three cyclic rotations of the increasing triple. -/
def Cyc (x y z : ℕ) : Prop :=
  (x < y ∧ y < z) ∨ (y < z ∧ z < x) ∨ (z < x ∧ x < y)

end CyclicStack

namespace CyclicStack.StackMachine

instance (x y z : ℕ) : Decidable (Cyc x y z) := by unfold Cyc; infer_instance

/-- A push is legal when no ordered pair of old entries forms a forbidden
triple with the new top. All triples of old entries retain their order. -/
def literalOK (x t : ℕ) (s : List ℕ) : Bool :=
  decide ((t :: s).Pairwise (fun y z => ¬ Cyc x y z))

/-- Pop entries until the first legal push. Return emitted entries and the new stack. -/
def move (ok : ℕ → ℕ → List ℕ → Bool) (x : ℕ) : List ℕ → List ℕ × List ℕ
  | [] => ([], [x])
  | t :: s =>
    if ok x t s then ([], x :: t :: s)
    else let (p, r) := move ok x s; (t :: p, r)

def run (ok : ℕ → ℕ → List ℕ → Bool) : List ℕ → List ℕ → List ℕ × List ℕ
  | [], s => ([], s)
  | x :: w, s =>
    let (p, r) := move ok x s
    let (q, k) := run ok w r
    (p ++ q, k)

def drain (state : List ℕ × List ℕ) : List ℕ := state.1 ++ state.2

def firstStack (w : List ℕ) : List ℕ := drain (run literalOK w [])

/-- West's ordinary stack accepts x precisely when its old top exceeds x. -/
def westOK (x t : ℕ) (_ : List ℕ) : Bool := decide (x < t)

def westStack (w : List ℕ) : List ℕ := drain (run westOK w [])

/-- Enumerate the permutations of 1,...,n and test both literal machines. -/
def literalCount (n : ℕ) : ℕ :=
  let id := List.range' 1 n
  (id.permutations.filter (fun w => westStack (firstStack w) == id)).length

/-- Zhan–Bie Conjecture 1 in terms of the literal machines. -/
def conjectureOne : Prop := ∀ n : ℕ, literalCount (n + 1) = Nat.largeSchroder n

/-- The three worked examples of the paper: Figure 1, Figure 2 and SC(ξ₄). -/
example : westStack [3, 1, 2, 4] = [1, 2, 3, 4] := by decide
example : firstStack [3, 1, 2, 4] = [2, 1, 4, 3] := by decide
example : westStack (firstStack [1, 3, 2, 4]) = [3, 1, 2, 4] := by decide

end CyclicStack.StackMachine
