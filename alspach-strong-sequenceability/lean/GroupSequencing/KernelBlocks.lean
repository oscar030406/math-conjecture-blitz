import GroupSequencing.KernelBlocksStatement
import Mathlib.Tactic.Linarith

namespace GroupSequencing

variable {G : Type*} [AddCommGroup G]

private def prefixSums : List G → List G
  | [] => []
  | a :: w => a :: (prefixSums w).map (a + ·)

private theorem length_prefixSums (w : List G) : (prefixSums w).length = w.length := by
  induction w with
  | nil => rfl
  | cons a w ih => simp [prefixSums, ih]

private theorem prefix_sum_mem (u v : List G) (hu : u ≠ []) : u.sum ∈ prefixSums (u ++ v) := by
  induction u with
  | nil => exact (hu rfl).elim
  | cons a u ih =>
    by_cases h : u = []
    · simp [h, prefixSums]
    · exact List.mem_cons_of_mem _ (List.mem_map_of_mem (ih h))

/-- Prepending x only introduces zero-sum intervals that begin at x. -/
private theorem prepend_open {x : G} {w : List G} (hw : OpenPath w) (hx : x ≠ 0)
    (hf : x ∉ (prefixSums w).map Neg.neg) : OpenPath (x :: w) := by
  intro u b v h hb hz
  cases u with
  | nil =>
    cases b with
    | nil => exact hb rfl
    | cons a t =>
      obtain ⟨rfl, heq⟩ := List.cons.inj (show x :: w = a :: (t ++ v) by simpa using h)
      by_cases ht : t = []
      · exact hx (by simpa [ht] using hz)
      · apply hf
        have he : x = -t.sum := by
          have hz' : x + t.sum = 0 := hz
          simpa using congrArg (· - t.sum) hz'
        rw [he, heq]
        exact List.mem_map_of_mem (prefix_sum_mem t v ht)
  | cons a t =>
    have heq : x :: w = a :: (t ++ b ++ v) := h
    exact hw t b v (List.cons.inj heq).2 hb hz

/-- Keep taking unused elements until the path is at least as long as the unused pool. -/
private theorem grow_path [DecidableEq G] (R : Finset G) (w : List G)
    (hR : 0 ∉ R) (hw : OpenPath w) :
    ∃ q : List G, ∃ S : Finset G, OpenPath q ∧ 0 ∉ S ∧ S.card ≤ q.length ∧
      (q ++ S.toList).Perm (w ++ R.toList) := by
  by_cases hstop : R.card ≤ w.length
  · exact ⟨w, R, hw, hR, hstop, .refl _⟩
  · let bad := (prefixSums w).map Neg.neg
    have hc : bad.toFinset.card ≤ w.length := by
      simpa [bad, length_prefixSums] using bad.toFinset_card_le
    obtain ⟨x, hx, hf⟩ := Finset.exists_mem_notMem_of_card_lt_card (lt_of_le_of_lt hc (by omega : w.length < R.card))
    have ho := prepend_open hw (fun he => hR (he ▸ hx)) (by simpa [bad] using hf)
    have hr : 0 ∉ R.erase x := fun h => hR (Finset.mem_of_mem_erase h)
    obtain ⟨q, S, hq, hs, hn, hp⟩ := grow_path (R.erase x) (x :: w) hr ho
    have hperm : R.toList.Perm (x :: (R.erase x).toList) := by
      simpa [Finset.insert_erase hx] using Finset.toList_insert (s := R.erase x) (Finset.notMem_erase x R)
    exact ⟨q, S, hq, hs, hn, hp.trans (List.perm_middle.symm.trans (hperm.symm.append_left w))⟩
termination_by R.card
decreasing_by exact Finset.card_erase_lt_of_mem hx

theorem kernelBlocks : KernelBlocksStatement := by
  classical
  intro G _ A g
  induction g generalizing A with
  | zero =>
    intro _ hc
    have h : A = ∅ := Finset.card_eq_zero.mp (by simpa using hc)
    subst A
    exact ⟨[], by simp, by simp, by simp⟩
  | succ g ih =>
    intro hA hc
    have he : OpenPath ([] : List G) := by
      intro u b v h hb
      simp_all
    obtain ⟨w, S, hw, hs, hn, hp⟩ := grow_path A [] hA he
    have hp' : (w ++ S.toList).Perm A.toList := by simpa using hp
    have hlen : w.length + S.card = A.card := by simpa using hp'.length_eq
    rw [pow_succ] at hc
    obtain ⟨blocks, hcount, hperm, hopen⟩ := ih S hs (by omega)
    refine ⟨w :: blocks, by simpa using hcount, (hperm.append_left w).trans hp', ?_⟩
    intro b hb
    rcases List.mem_cons.mp hb with rfl | hm
    · exact hw
    · exact hopen b hm

#print axioms kernelBlocks

/-- Lemma 4.3 with a base case: if every set of at most `b` nonzero elements is at
most two path lists, then fewer than `(b + 1) * 2 ^ g` nonzero elements are at most
`g + 2` path lists. -/
theorem kernelBlocksTwo [DecidableEq G] {b : ℕ}
    (two : ∀ X : Finset G, 0 ∉ X → X.card ≤ b → ∃ blocks : List (List G),
      blocks.length ≤ 2 ∧ blocks.flatten.Perm X.toList ∧ ∀ w ∈ blocks, OpenPath w)
    (A : Finset G) (g : ℕ) (hA : 0 ∉ A) (hc : A.card < (b + 1) * 2 ^ g) :
    ∃ blocks : List (List G), blocks.length ≤ g + 2 ∧ blocks.flatten.Perm A.toList ∧
      ∀ w ∈ blocks, OpenPath w := by
  induction g generalizing A with
  | zero => exact (two A hA (by simpa using Nat.lt_succ_iff.1 hc)).imp fun _ h => ⟨by omega, h.2⟩
  | succ g ih =>
    have he : OpenPath ([] : List G) := by intro u b v h hb; simp_all
    obtain ⟨w, S, hw, hs, hn, hp⟩ := grow_path A [] hA he
    have hp' : (w ++ S.toList).Perm A.toList := by simpa using hp
    have hlen : w.length + S.card = A.card := by simpa using hp'.length_eq
    rw [pow_succ] at hc
    obtain ⟨blocks, hcount, hperm, hopen⟩ := ih S hs (by nlinarith)
    refine ⟨w :: blocks, by simpa using hcount, (hperm.append_left w).trans hp', ?_⟩
    intro b hb
    rcases List.mem_cons.mp hb with rfl | hm
    · exact hw
    · exact hopen b hm

end GroupSequencing
