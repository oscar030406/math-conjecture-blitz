import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Int.Basic

namespace FugledeNine

/-- An integer-valued occupancy of mean one with a cell of mass at least three
has positive centered third moment. -/
def CenteredMomentStatement : Prop :=
  ∀ f : Fin 32 → ℕ, ∑ i, f i = 32 → (∃ i, 3 ≤ f i) →
    0 < ∑ i, ((f i : ℤ) - 1) ^ 3

end FugledeNine
