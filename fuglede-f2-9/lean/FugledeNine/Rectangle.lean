import FugledeNine.RectangleStatement
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace FugledeNine

theorem walshRectangle : WalshRectangleStatement := by
  intro A U V hA hU hV
  have hn : A * (U * A).transpose ≠ 0 := by
    intro hz
    have hzero : A * A.transpose = 0 := calc
      _ = (A * (U * A).transpose) * U := by
        simp [Matrix.transpose_mul, Matrix.mul_assoc, hU]
      _ = 0 := by rw [hz, Matrix.zero_mul]
    apply hA
    ext i j
    have hs := congrArg (fun M : Matrix (Fin 4) (Fin 4) ℚ => M i i) hzero
    have hs' : (∑ x, A i x * A i x) = 0 := by
      simpa [Matrix.mul_apply, Matrix.transpose_apply] using hs
    have hzeroj := (Finset.sum_eq_zero_iff_of_nonneg
      (fun x (_ : x ∈ (Finset.univ : Finset (Fin 4))) => mul_self_nonneg (A i x))).1
      hs' j (Finset.mem_univ j)
    simpa using hzeroj
  have ha : ∃ i k, (A * (U * A).transpose) i k ≠ 0 := by
    by_contra! hz
    exact hn (Matrix.ext fun i k => hz i k)
  obtain ⟨i, k, hik⟩ := ha
  have heq : A * V * (U * A * V).transpose = A * (U * A).transpose := by
    simp only [Matrix.transpose_mul]
    calc
      _ = A * ((V * V.transpose) * (A.transpose * U.transpose)) := by
        simp only [Matrix.mul_assoc]
      _ = _ := by rw [hV, Matrix.one_mul]
  have hik' : (A * V * (U * A * V).transpose) i k ≠ 0 := by rwa [heq]
  rw [Matrix.mul_apply] at hik hik'
  obtain ⟨j, _, hj⟩ := Finset.exists_ne_zero_of_sum_ne_zero hik
  obtain ⟨l, _, hl⟩ := Finset.exists_ne_zero_of_sum_ne_zero hik'
  exact ⟨i, j, k, l, left_ne_zero_of_mul hj, right_ne_zero_of_mul hj,
    left_ne_zero_of_mul hl, right_ne_zero_of_mul hl⟩

end FugledeNine
