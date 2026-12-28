import GroupSequencing.CosetStatement
import GroupSequencing.Small
import GroupSequencing.TwoBlocks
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

/-- Step 3 of the proof of the coset theorem: weave at most `m + 1` kernel blocks around `ys`. -/
private theorem weave_blocks {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (f : G →+ Q)
    (c : Q) (K : Finset G) (ys : List G) (hK : ∀ x ∈ K, f x = 0) (hy : ∀ y ∈ ys, f y = c)
    (hn : ∀ j : ℕ, 0 < j → j ≤ ys.length → j • c ≠ 0) (blocks : List (List G))
    (hcount : blocks.length ≤ ys.length + 1) (hp : blocks.flatten.Perm K.toList)
    (ho : ∀ w ∈ blocks, OpenPath w) :
    ∃ w : List G, w.Perm (K.toList ++ ys) ∧ ys.Sublist w ∧ OpenPath w := by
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

/-- The coset theorem for a bound `s ≥ 2` on the sequenceable sets: Lemma 5.1 and
Corollary 4.2 give at most `m + 1` kernel blocks, and Step 3 weaves them. -/
private theorem coset_of_small {s : ℕ} (hs : 2 ≤ s)
    (small : ∀ {G : Type} [AddCommGroup G] [DecidableEq G] (A : Finset G),
      0 ∉ A → A.card ≤ s → BinaryFive.Sequenceable A)
    {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (f : G →+ Q) (c : Q)
    (K : Finset G) (ys : List G) (hzero : 0 ∉ K) (hK : ∀ x ∈ K, f x = 0)
    (hy : ∀ y ∈ ys, f y = c) (hn : ∀ j : ℕ, 0 < j → j ≤ ys.length → j • c ≠ 0)
    (hm : 0 < ys.length) (hc : K.card < (2 * s + 1) * 2 ^ (ys.length - 1)) :
    ∃ w : List G, w.Perm (K.toList ++ ys) ∧ ys.Sublist w ∧ OpenPath w := by
  classical
  obtain ⟨blocks, hcount, hp, ho⟩ :=
    kernelBlocksTwo (fun X hX hXc => twoBlocks hs (fun A => small A) X hX hXc) K _ hzero hc
  exact weave_blocks f c K ys hK hy hn blocks (by omega) hp ho

theorem cosetSequencing : CosetStatement :=
  fun f c K ys hzero hK hy hn hm hc => coset_of_small (s := 7) (by norm_num)
    (fun A => smallSequenceable A) f c K ys hzero hK hy hn hm hc

theorem cosetSequencingOfSmall : CosetOfSmallStatement :=
  fun _ hs small _ _ _ _ f c K ys hzero hK hy hn hm hc =>
    coset_of_small hs small f c K ys hzero hK hy hn hm hc

#print axioms cosetSequencing
#print axioms cosetSequencingOfSmall

end GroupSequencing
