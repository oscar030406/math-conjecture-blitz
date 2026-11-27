import Mathlib.Data.Fintype.Powerset

namespace GroupSequencing

/-- Images of the first `k` positions under permutations that move each
position by at most `b`. Positions are numbered from zero. -/
noncomputable def reachablePrefixes (n k b : ℕ) : Finset (Finset (Fin n)) := by
  classical
  exact Finset.univ.filter fun S =>
    ∃ π : Equiv.Perm (Fin n),
      (∀ i : Fin n, i.val ≤ (π i).val + b ∧ (π i).val ≤ i.val + b) ∧
      S = (Finset.univ.filter fun i : Fin n => i.val < k).image π

/-- The displacement bound limits the number of possible prefix position sets. -/
def LocalPrefixesStatement : Prop :=
  ∀ n k b : ℕ, (reachablePrefixes n k b).card ≤ 2 ^ (2 * b)

end GroupSequencing
