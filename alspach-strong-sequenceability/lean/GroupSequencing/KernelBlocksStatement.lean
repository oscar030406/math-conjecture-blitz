import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Finset.Card

namespace GroupSequencing

/-- Every nonempty interval has nonzero sum, including the whole word. -/
def OpenPath {G : Type*} [AddCommGroup G] (xs : List G) : Prop :=
  ∀ u b v : List G, xs = u ++ b ++ v → b ≠ [] → b.sum ≠ 0

/-- A set of fewer than 2^g nonzero elements can be split into g or fewer open paths. -/
def KernelBlocksStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] (A : Finset G) (g : ℕ),
    0 ∉ A → A.card < 2 ^ g →
      ∃ blocks : List (List G), blocks.length ≤ g ∧ blocks.flatten.Perm A.toList ∧
        ∀ w ∈ blocks, OpenPath w

end GroupSequencing
