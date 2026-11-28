import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card

namespace FugledeNine

def FourBitPackingStatement : Prop :=
  ∀ S : Finset (Fin 4 → Bool),
    (∀ a ∈ S, ∀ b ∈ S, a ≠ b → 3 ≤ ∑ i, (if a i = b i then 0 else 1 : ℕ)) →
    S.card ≤ 2

end FugledeNine
