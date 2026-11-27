import GroupSequencing.LocalPrefixesStatement
import Mathlib.Order.Interval.Finset.Nat

namespace GroupSequencing

theorem card_reachablePrefixes : LocalPrefixesStatement := by
  intro n k b
  let window := Finset.Ico (k - b) (k + b)
  let encode (S : Finset (Fin n)) := S.image Fin.val ∩ window
  have bounds {S : Finset (Fin n)} (hS : S ∈ reachablePrefixes n k b) (x : Fin n) :
      (x.val < k - b → x ∈ S) ∧ (x ∈ S → x.val < k + b) := by
    simp only [reachablePrefixes, Finset.mem_filter, Finset.mem_univ, true_and] at hS
    obtain ⟨π, hmove, rfl⟩ := hS
    constructor
    · intro hx
      have hpre := (hmove (π.symm x)).1
      rw [Equiv.apply_symm_apply] at hpre
      exact Finset.mem_image.mpr
        ⟨π.symm x, Finset.mem_filter.mpr ⟨Finset.mem_univ _, by omega⟩, π.apply_symm_apply x⟩
    · intro hx
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      have hprefix := (Finset.mem_filter.mp hi).2
      have hpost := (hmove i).2
      omega
  have maps : Set.MapsTo encode ↑(reachablePrefixes n k b) ↑window.powerset := by
    intro S _
    exact Finset.mem_powerset.mpr fun _ hx => (Finset.mem_inter.mp hx).2
  have injective : Set.InjOn encode ↑(reachablePrefixes n k b) := by
    intro S hS T hT hST
    ext x
    by_cases hleft : x.val < k - b
    · exact iff_of_true ((bounds hS x).1 hleft) ((bounds hT x).1 hleft)
    by_cases hright : x.val < k + b
    · have hx : x.val ∈ window := Finset.mem_Ico.mpr ⟨by omega, hright⟩
      have mem_encode (U : Finset (Fin n)) : x.val ∈ encode U ↔ x ∈ U := by
        simp [encode, hx, Finset.mem_image, Fin.val_inj]
      rw [← mem_encode S, hST, mem_encode T]
    · exact iff_of_false (hright ∘ (bounds hS x).2) (hright ∘ (bounds hT x).2)
  have hwindow : window.card ≤ 2 * b := by
    dsimp [window]
    rw [Nat.card_Ico]
    omega
  calc
    (reachablePrefixes n k b).card ≤ window.powerset.card :=
      Finset.card_le_card_of_injOn encode maps injective
    _ = 2 ^ window.card := Finset.card_powerset _
    _ ≤ 2 ^ (2 * b) := Nat.pow_le_pow_right (by decide) hwindow

#print axioms card_reachablePrefixes

end GroupSequencing
