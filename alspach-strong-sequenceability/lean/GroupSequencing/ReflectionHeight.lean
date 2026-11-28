import GroupSequencing.ReflectionHeightStatement
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Abel

namespace GroupSequencing

/-- Reindex one copy of the finite sum by the reflection. -/
theorem reflectionHeight : ReflectionHeightStatement := by
  classical
  intro I G Q _ _ _ π j c s g hker hinv hpair htotal hπ
  let z := ∑ i, c i • s i
  have hreindex : (∑ i, c i • s (j i)) = z := by
    calc
      (∑ i, c i • s (j i)) = ∑ i, c (j i) • s (j i) := by simp only [hinv]
      _ = z := Equiv.sum_comp j (fun i => c i • s i)
  have hdouble : z + z = g + g := by
    calc
      z + z = (∑ i, c i • s i) + (∑ i, c i • s (j i)) := by rw [hreindex]
      _ = ∑ i, c i • (s i + s (j i)) := by simp only [zsmul_add, Finset.sum_add_distrib]
      _ = ∑ i, c i • g := by simp only [hpair]
      _ = (∑ i, c i) • g := Finset.sum_smul.symm
      _ = g + g := by rw [htotal, two_zsmul]
  apply sub_eq_zero.mp
  apply hker
  · rw [map_sub, hπ, sub_self]
  · change (z - g) + (z - g) = 0
    calc
      _ = (z + z) - (g + g) := by abel
      _ = 0 := sub_eq_zero.mpr hdouble

end GroupSequencing
