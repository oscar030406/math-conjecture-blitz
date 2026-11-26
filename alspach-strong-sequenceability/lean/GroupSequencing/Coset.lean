import GroupSequencing.CosetStatement
import GroupSequencing.KernelBlocks
import GroupSequencing.Weave

namespace GroupSequencing

private theorem constant_path {Q : Type*} [AddCommGroup Q] (c : Q) (xs : List Q)
    (hs : ∀ x ∈ xs, x = c) (hn : ∀ j : ℕ, 0 < j → j ≤ xs.length → j • c ≠ 0) :
    OpenPath xs := by
  intro u b v he hb
  have hbc : ∀ x ∈ b, x = c := fun x hx => hs x (by simp [he, hx])
  have hlen : b.length ≤ xs.length := by simp [he]; omega
  have hpos : 0 < b.length := List.length_pos_iff.mpr hb
  have hsum : b.sum = b.length • c := by
    exact (congrArg List.sum (List.eq_replicate_of_mem hbc)).trans (List.sum_replicate ..)
  rw [hsum]
  exact hn _ hpos hlen

/-- Place one separator between each successive pair of blocks. -/
private theorem place_separators {G : Type*} (blocks : List (List G)) (ys : List G)
    (hc : blocks.length = ys.length + 1) :
    ∃ stages : List (List G × G), ∃ tail : List G,
      stages.map Prod.fst ++ [tail] = blocks ∧ stages.map Prod.snd = ys ∧
      (interleave stages tail).Perm (blocks.flatten ++ ys) := by
  induction ys generalizing blocks with
  | nil =>
    cases blocks with
    | nil => simp at hc
    | cons b bs =>
      have hempty : bs = [] := by simpa using hc
      subst bs
      exact ⟨[], b, rfl, rfl, by simp [interleave]⟩
  | cons y ys ih =>
    cases blocks with
    | nil => simp at hc
    | cons b bs =>
      obtain ⟨stages, tail, hblocks, hy, hp⟩ := ih bs (by simpa using hc)
      refine ⟨(b, y) :: stages, tail, ?_, ?_, ?_⟩
      · simpa using congrArg (b :: ·) hblocks
      · simpa using congrArg (y :: ·) hy
      · have hr := ((hp.cons y).trans List.perm_middle.symm).append_left b
        simpa [interleave, List.append_assoc] using hr

/-- The separators of an interleaving appear in it in their given order. -/
private theorem separators_sublist {G : Type*} (stages : List (List G × G)) (tail : List G) :
    (stages.map Prod.snd).Sublist (interleave stages tail) := by
  induction stages with
  | nil => exact List.nil_sublist _
  | cons a rest ih =>
    change (a.2 :: rest.map Prod.snd).Sublist (a.1 ++ a.2 :: interleave rest tail)
    exact (ih.cons_cons a.2).trans (List.sublist_append_right a.1 _)

theorem cosetSequencing : CosetStatement := by
  intro G Q _ _ f c K ys hzero hK hy hn hc
  obtain ⟨blocks, hcount, hp, ho⟩ := kernelBlocks K (ys.length + 1) hzero hc
  let padded := blocks ++ List.replicate (ys.length + 1 - blocks.length) ([] : List G)
  have hlen : padded.length = ys.length + 1 := by simp [padded]; omega
  have hflat : padded.flatten = blocks.flatten := by simp [padded]
  have hvalid : ∀ w ∈ padded, OpenPath w ∧ ∀ x ∈ w, f x = 0 := by
    intro w hw
    rcases List.mem_append.mp hw with hw | hw
    · refine ⟨ho w hw, fun x hx => hK x ?_⟩
      exact Finset.mem_toList.mp (hp.subset (List.mem_flatten.mpr ⟨w, hw, hx⟩))
    · obtain rfl := (List.mem_replicate.mp hw).2
      exact ⟨by intro u b v he hb; simp_all, by simp⟩
  obtain ⟨stages, tail, hstages, hys, hperm⟩ := place_separators padded ys hlen
  have hproj : stages.map (fun a => f a.2) = ys.map f := by simp [← hys, List.map_map]
  have hquot : OpenPath (ys.map f) := by
    apply constant_path c
    · intro z hz
      obtain ⟨y, hmem, rfl⟩ := List.mem_map.mp hz
      exact hy y hmem
    · simpa using hn
  have hstage : ∀ a ∈ stages, OpenPath a.1 ∧ ∀ x ∈ a.1, f x = 0 := by
    intro a ha
    apply hvalid
    rw [← hstages]
    exact List.mem_append_left _ (List.mem_map_of_mem ha)
  have htail := hvalid tail (by rw [← hstages]; simp)
  refine ⟨interleave stages tail, ?_, hys ▸ separators_sublist stages tail,
    weaveOpenPath f stages tail (hproj ▸ hquot) hstage htail.1 htail.2⟩
  rw [hflat] at hperm
  exact hperm.trans (hp.append_right ys)

#print axioms cosetSequencing

end GroupSequencing
