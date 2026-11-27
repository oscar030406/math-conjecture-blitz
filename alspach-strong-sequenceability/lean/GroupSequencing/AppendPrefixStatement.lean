import Mathlib.Algebra.BigOperators.Group.List.Basic

namespace GroupSequencing

/-- Prefix sums at indices from zero to the length of the list are pairwise distinct. -/
def DistinctPrefixSums {G : Type*} [AddCommGroup G] (xs : List G) : Prop :=
  ∀ i j : ℕ, i < j → j ≤ xs.length → (xs.take i).sum ≠ (xs.take j).sum

/-- Appending an element keeps the prefix sums distinct if the new sum differs
from all the old sums, including the sum of the empty prefix. -/
def AppendPrefixStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] (xs : List G) (d : G),
    DistinctPrefixSums xs →
    (∀ i : ℕ, i ≤ xs.length → (xs.take i).sum ≠ xs.sum + d) →
    DistinctPrefixSums (xs ++ [d])

end GroupSequencing
