import Mathlib.Algebra.BigOperators.Group.List.Basic

namespace GroupSequencing

variable {G : Type*} [AddCommGroup G]

/-- No nonempty zero-sum interval starts after the first position.
Equivalently, the nonempty prefix sums are pairwise distinct. -/
def Valid (xs : List G) : Prop :=
  ∀ u b v : List G, xs = u ++ b ++ v → u ≠ [] → b ≠ [] → b.sum ≠ 0

/-- Every nonempty proper interval has nonzero sum. -/
def Sequencing (xs : List G) : Prop :=
  ∀ u b v : List G, xs = u ++ b ++ v → b ≠ [] →
    (u ≠ [] ∨ v ≠ []) → b.sum ≠ 0

/-- Cut a valid zero-sum ordering at any chosen term and delete that term.
Every nonempty interval of the rotated remainder, including the whole list, has nonzero sum. -/
def DeleteAtCutStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] (l r : List G) (x : G),
    (l ++ [x] ++ r).sum = 0 → Valid (l ++ [x] ++ r) →
      ∀ u b v : List G, r ++ l = u ++ b ++ v → b ≠ [] → b.sum ≠ 0

end GroupSequencing
