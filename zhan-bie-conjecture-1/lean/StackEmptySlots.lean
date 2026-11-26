import StackSingleGroupEquiv

/-! Deleting empty slots preserves the actual low postorder word. The mask
records every empty position for the inverse. -/
namespace StackEmptySlots

open CyclicStack.StackMachine StackLayouts StackSingleGroupEquiv
open StackGroups (lowWord)
open StackSlots (MarkedSlots)
open StackMarkedShape (Marked nodes blocks)

private def splitSlots : List Tree → List Bool × List Tree
  | [] => ([], [])
  | .empty :: ss => (true :: (splitSlots ss).1, (splitSlots ss).2)
  | (.node l k r) :: ss => (false :: (splitSlots ss).1, .node l k r :: (splitSlots ss).2)

private def merge : List Bool → List Tree → List Tree
  | [], _ => []
  | true :: bs, xs => .empty :: merge bs xs
  | false :: bs, x :: xs => x :: merge bs xs
  | false :: bs, [] => .empty :: merge bs []

private lemma split_spec (ss : List Tree) :
    (splitSlots ss).1.length = ss.length ∧
    (splitSlots ss).2.length = (splitSlots ss).1.count false ∧
    lowWord (splitSlots ss).2 = lowWord ss ∧
    (Proper (splitSlots ss).2 ↔ ∀ t ∈ ss, t.post.Pairwise (· > ·)) ∧
    merge (splitSlots ss).1 (splitSlots ss).2 = ss := by
  induction ss with
  | nil => simp [splitSlots, Proper, merge]
  | cons t ss ih =>
    obtain ⟨hl, hn, hw, hp, he⟩ := ih
    simp only [lowWord] at hw
    simp only [Proper] at hp
    cases t <;> simp [splitSlots, merge, hl, hn, he, hw, lowWord, Tree.post, Proper, hp]

private lemma split_merge (bs : List Bool) (xs : List Tree) (h : xs.length = bs.count false)
    (proper : Proper xs) : splitSlots (merge bs xs) = (bs, xs) := by
  induction bs generalizing xs with
  | nil =>
    obtain rfl : xs = [] := List.length_eq_zero_iff.mp (by simpa using h)
    rfl
  | cons b bs ih =>
    cases b with
    | true =>
      have he := ih xs (by simpa using h) proper
      simp [merge, splitSlots, he]
    | false =>
      cases xs with
      | nil => simp at h
      | cons t xs =>
        have ht := (proper t (.head _)).1
        have he := ih xs (by simpa using h) (fun u hu => proper u (.tail _ hu))
        cases t with
        | empty => exact (ht rfl).elim
        | node => simp [merge, splitSlots, he]

private abbrev Parts (c k l : Nat) := {p : List Bool × Run c l //
  p.1.length = k ∧ p.2.val.length = p.1.count false}

private def separate (c k l : Nat) : Group c k l ≃ Parts c k l where
  toFun := fun ⟨ss, hk, hl, h⟩ => by
    have sp := split_spec ss
    have word := sp.2.2.1
    have perm : (lowWord ss).Perm (List.range' c l) := by simpa [hl] using h.1
    let xs : Run c l :=
      ⟨(splitSlots ss).2, word ▸ perm, word ▸ h.2.1, sp.2.2.2.1.mpr h.2.2⟩
    exact ⟨((splitSlots ss).1, xs), sp.1.trans hk, sp.2.1⟩
  invFun := fun ⟨⟨bs, xs⟩, hk, h⟩ => by
    let ss := merge bs xs.val
    have e : splitSlots ss = (bs, xs.val) := split_merge bs xs.val h xs.property.2.2
    have sp := split_spec ss
    have len : bs.length = ss.length := by simpa only [e] using sp.1
    have word : lowWord xs.val = lowWord ss := by simpa only [e] using sp.2.2.1
    have proper : Proper xs.val ↔ ∀ t ∈ ss, t.post.Pairwise (· > ·) := by
      simpa only [e] using sp.2.2.2.1
    have sz : rawSize ss = l := by
      simpa [rawSize, word] using xs.property.1.length_eq
    refine ⟨ss, len.symm.trans hk, sz, ?_, ?_, proper.mp xs.property.2.2⟩
    · rw [sz, ← word]
      exact xs.property.1
    · exact word ▸ xs.property.2.1
  left_inv p := Subtype.ext (split_spec p.val).2.2.2.2
  right_inv := by
    rintro ⟨⟨bs, xs⟩, _, h⟩
    have e := split_merge bs xs.val h xs.property.2.2
    apply Subtype.ext
    apply Prod.ext
    · exact congrArg (fun p : List Bool × List Tree => p.1) e
    · exact Subtype.ext (congrArg (fun p : List Bool × List Tree => p.2) e)

/-- Apply the marked-tree bijection to the occupied slots of this alphabet. -/
noncomputable def groupEquiv (c k l : Nat) : Group c k l ≃ PackedGroup k l :=
  let f (bs : List Bool) := nonemptyGroupEquiv c (bs.count false) l
  (separate c k l).trans ((Equiv.mk
    (fun ⟨⟨bs, xs⟩, hk, hc⟩ =>
      let v := f bs ⟨xs, hc⟩
      (⟨(bs, v.val), hk, v.property.1, v.property.2.symm⟩ : Marked k l))
    (fun ⟨⟨bs, m⟩, hk, hl, hb⟩ =>
      let v := (f bs).symm ⟨m, hl, hb.symm⟩
      ⟨(bs, v.val), hk, v.property⟩)
    (by
      rintro ⟨⟨bs, xs⟩, hk, hc⟩
      exact Subtype.ext (congrArg (fun v => (bs, v.val)) ((f bs).symm_apply_apply ⟨xs, hc⟩)))
    (by
      rintro ⟨⟨bs, m⟩, hk, hl, hb⟩
      exact Subtype.ext (congrArg (fun v => (bs, v.val))
        ((f bs).apply_symm_apply ⟨m, hl, hb.symm⟩)))).trans (StackMarkedShape.markedEquiv k l))

end StackEmptySlots
