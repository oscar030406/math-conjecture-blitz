import GroupSequencing.Certificates.Tables
import GroupSequencing.Certificates.Check7
import Mathlib.Tactic.IntervalCases

/-!
# Lemma 4.1: sets of at most seven elements

The certificate tables of `Certificates` pass `Table.check`, so their root states
satisfy `Claim`. A set of `k ≤ 7` nonzero elements, labelled in any order, is a
labelling of the root state, so it is sequenceable.
-/

namespace GroupSequencing

open Small Finset

private theorem claim_zero : Claim 0 1 := fun G _ _ x _ _ => by
  refine ⟨[], by simp, by simp, fun i n hn hend hproper => by simp at hproper⟩

private theorem claim_of_table {k : ℕ} {t : Table} (h : t.check k = true)
    (hf : (t.find? 1).isSome = true) : Claim k 1 := by
  obtain ⟨e, he⟩ := Option.isSome_iff_exists.1 hf
  exact Table.claim h he

private theorem claim_one {k : ℕ} (hk : k ≤ 7) : Claim k 1 := by
  interval_cases k
  · exact claim_zero
  · exact claim_of_table table1_check (by decide +kernel)
  · exact claim_of_table table2_check (by decide +kernel)
  · exact claim_of_table table3_check (by decide +kernel)
  · exact claim_of_table table4_check (by decide +kernel)
  · exact claim_of_table table5_check (by decide +kernel)
  · exact claim_of_table table6_check (by decide +kernel)
  · exact claim_of_table table7_check (by decide +kernel)

theorem smallSequenceable : SmallStatement := by
  intro G _ _ A h0 hk
  set l := A.toList
  have hlen : l.length = A.card := Finset.length_toList A
  have hnd : l.Nodup := Finset.nodup_toList A
  let x : ℕ → G := fun i => l.getD i 0
  have hx_get : ∀ i (h : i < A.card), x i = l[i] := fun i h =>
    List.getD_eq_getElem _ _ (hlen ▸ h)
  have hx : Labelling A.card x :=
    ⟨fun a ha b hb h => by
      have ha' := mem_range.1 ha
      have hb' := mem_range.1 hb
      rw [hx_get a ha', hx_get b hb'] at h
      exact (hnd.getElem_inj_iff).1 h,
     fun i hi h => h0 (by
      rw [← h, hx_get i hi, ← Finset.mem_toList]; exact List.getElem_mem _)⟩
  have himage : (range A.card).image x = A := by
    ext g; rw [mem_image, ← Finset.mem_toList, List.mem_iff_getElem]
    constructor
    · rintro ⟨i, hi, rfl⟩; exact ⟨i, hlen ▸ mem_range.1 hi, (hx_get i (mem_range.1 hi)).symm⟩
    · rintro ⟨i, hi, rfl⟩; exact ⟨i, mem_range.2 (hlen ▸ hi), hx_get i (hlen ▸ hi)⟩
  rw [← himage]
  exact Claim.root (claim_one hk) hx

#print axioms smallSequenceable

end GroupSequencing
