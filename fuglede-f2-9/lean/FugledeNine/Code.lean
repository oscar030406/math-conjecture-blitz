import FugledeNine.CodeStatement
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace FugledeNine

/-- In each of four columns, at most two of the three pairs of bits disagree. -/
theorem fourBitPacking : FourBitPackingStatement := by
  intro S separated
  by_contra! large
  obtain ⟨a, b, c, ha, hb, hc, hab, hac, hbc⟩ := Finset.two_lt_card_iff.mp large
  have ab := separated a ha b hb hab
  have ac := separated a ha c hc hac
  have bc := separated b hb c hc hbc
  have bound : ∑ i, ((if a i = b i then 0 else 1 : ℕ) +
      (if a i = c i then 0 else 1) + (if b i = c i then 0 else 1)) ≤ ∑ _ : Fin 4, 2 := by
    apply Finset.sum_le_sum
    intro i _
    cases a i <;> cases b i <;> cases c i <;> decide
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin] at bound
  have eight : 4 • (2 : ℕ) = 8 := by decide
  rw [eight] at bound
  omega

end FugledeNine
