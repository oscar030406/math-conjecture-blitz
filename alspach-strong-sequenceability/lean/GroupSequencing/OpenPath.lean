import Mathlib.Algebra.BigOperators.Group.List.Basic

namespace GroupSequencing

/-- Every nonempty interval has nonzero sum, including the whole word. -/
def OpenPath {G : Type*} [AddCommGroup G] (xs : List G) : Prop :=
  ∀ u b v : List G, xs = u ++ b ++ v → b ≠ [] → b.sum ≠ 0

end GroupSequencing
