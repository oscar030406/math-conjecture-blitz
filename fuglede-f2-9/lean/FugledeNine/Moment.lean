import FugledeNine.MomentStatement
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace FugledeNine

theorem centeredMoment : CenteredMomentStatement := by
  intro f hmean hcell
  obtain ⟨j, hj⟩ := hcell
  let g (i : Fin 32) : ℤ := f i - 1
  have hsum : ∑ i, g i = 0 := by
    have hcast : (∑ i, (f i : ℤ)) = 32 := by rw [← Nat.cast_sum, hmean]; rfl
    simp [g, Finset.sum_sub_distrib, hcast]
  have hnonneg (i : Fin 32) : 0 ≤ g i ^ 3 - g i := by
    have hi : -1 ≤ g i := by dsimp [g]; omega
    by_cases h : 1 ≤ g i
    · nlinarith [mul_nonneg (sub_nonneg.mpr h) (mul_nonneg (by omega : 0 ≤ g i) (by omega : 0 ≤ g i + 1))]
    · have hval : g i = -1 ∨ g i = 0 := by omega
      rcases hval with hval | hval <;> norm_num [hval]
  have hj' : 2 ≤ g j := by dsimp [g]; omega
  have hpos : 0 < g j ^ 3 - g j := by
    nlinarith [mul_pos (by omega : 0 < g j - 1) (mul_pos (by omega : 0 < g j) (by omega : 0 < g j + 1))]
  have hall : 0 < ∑ i, (g i ^ 3 - g i) :=
    Finset.sum_pos' (fun i _ => hnonneg i) ⟨j, Finset.mem_univ j, hpos⟩
  change 0 < ∑ i, g i ^ 3
  rwa [Finset.sum_sub_distrib, hsum, sub_zero] at hall

end FugledeNine
