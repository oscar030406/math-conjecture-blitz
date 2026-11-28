import Mathlib.Data.Nat.Basic

namespace GroupSequencing

/-- A bounded set of index pairs is empty if, at every marked pair, one
can change either coordinate and both allowed changes point the same way. -/
def OppositeIntersectionsStatement : Prop :=
  ∀ (R : ℕ → ℕ → Prop) (bound : ℕ),
    (∀ i j, R i j → j ≤ bound) →
    (∀ i j, R i j → ∃ i' j', R i' j ∧ R i j' ∧
      ((i < i' ∧ j < j') ∨ (i' < i ∧ j' < j))) →
    ∀ i j, ¬ R i j

end GroupSequencing
