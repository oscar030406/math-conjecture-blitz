import GroupSequencing.PairExchangeStatement
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Abel

namespace GroupSequencing

theorem pairExchange : PairExchangeStatement := by
  intro K V _ _ _ U x y u v a b hab hrel hsum hout
  let W := pairSpan U u v
  have hU : U ≤ W := le_sup_left
  have generators : Submodule.span K {u, v} ≤ W := le_sup_right
  have hu : u ∈ W := generators (Submodule.subset_span (by simp))
  have hv : v ∈ W := generators (Submodule.subset_span (by simp))
  have hxy : x + y ∈ W := hsum ▸ W.add_mem hu hv
  have hscaled : (a - b) • x ∈ W := by
    have heq : (a - b) • x = (a • x + b • y) - b • (x + y) := by
      rw [sub_smul, smul_add]
      abel
    rw [heq]
    exact W.sub_mem (hU hrel) (W.smul_mem b hxy)
  have hx : x ∈ W := by
    have mem := W.smul_mem (a - b)⁻¹ hscaled
    simpa only [smul_smul, inv_mul_cancel₀ (sub_ne_zero.mpr hab), one_smul] using mem
  have hy : y ∈ W := by
    have heq : y = (x + y) - x := by abel
    rw [heq]
    exact W.sub_mem hxy hx
  refine lt_of_le_of_ne (sup_le hU (Submodule.span_le.mpr ?_)) ?_
  · intro z hz
    rcases Set.mem_insert_iff.mp hz with rfl | h
    · exact hx
    · obtain rfl := Set.mem_singleton_iff.mp h
      exact hy
  · intro heq
    exact hout (heq.symm ▸ hu)

#print axioms pairExchange

end GroupSequencing
