import StackInputEquiv
import StackEmptySlots
import StackLayouts
import StackPlaneEquiv
import StackMachine
import StackSchroeder

/-! The input side of the bijection uses the published machines on all
permutations of 1,...,n. The output side uses Mathlib's large Schröder numbers. -/

namespace CyclicStack.ConjectureOne

open StackMachine

abbrev Sortable (n : ℕ) :=
  {p : List ℕ // p.Perm (List.range' 1 n) ∧ westStack (firstStack p) = List.range' 1 n}

/-- The literal enumeration counts each accepted permutation exactly once. -/
theorem literalCount_eq_card (n : ℕ) : literalCount n = Nat.card (Sortable n) := by
  let id := List.range' 1 n
  let words := id.permutations.filter (fun w => westStack (firstStack w) == id)
  have nd : words.Nodup := (List.nodup_permutations id (List.nodup_range' 1)).filter _
  let accepted : Finset (List ℕ) := ⟨(words : Multiset (List ℕ)), nd⟩
  let e : Sortable n ≃ ↥accepted := Equiv.subtypeEquivRight (fun w => by
    change (w.Perm id ∧ westStack (firstStack w) = id) ↔ w ∈ words
    simp [words, List.mem_permutations])
  rw [Nat.card_congr e, Nat.card_eq_fintype_card, Fintype.card_coe]
  rfl

/-- The complete bijection starts with the two original machines acting on
permutations of 1,...,n+1 and ends at all plane unary/binary trees of weight n. -/
noncomputable def sortableEquivTree (n : ℕ) : Sortable (n+1) ≃ Schroeder.Layer n := by
  exact (StackInputEquiv.inputEquiv n)
    |>.trans (StackLayouts.liftFields StackEmptySlots.groupEquiv n)
    |>.trans (StackPlaneEquiv.layoutEquiv n)
    |>.trans (Schroeder.codeEquivTree n)

/-- Conjecture 1 of Zhan and Bie, INTEGERS 26 (2026), A15, page 11. -/
theorem zhan_bie_conjecture_one : StackMachine.conjectureOne := by
  intro n
  exact (literalCount_eq_card (n+1)).trans
    ((Nat.card_congr (sortableEquivTree n)).trans (Schroeder.card_tree n))

#print axioms zhan_bie_conjecture_one

end CyclicStack.ConjectureOne
