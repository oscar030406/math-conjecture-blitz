import StackSlotRuns

namespace StackSingleGroupEquiv

open CyclicStack.StackMachine
open StackDecorations (Low lowCount)
open StackGroups (lowWord)

private def shape : Tree → Low Unit
  | .empty => .tip ()
  | .node l _ r => .fork (shape l) (shape r)

private def readPost : Low Unit → List ℕ → Tree
  | .tip _, _ => .empty
  | .fork l r, xs =>
    let tail := xs.drop (lowCount l)
    .node (readPost l (xs.take (lowCount l))) ((tail.drop (lowCount r)).headD 0)
      (readPost r (tail.take (lowCount r)))

private def readIn : Low Unit → List ℕ → Tree
  | .tip _, _ => .empty
  | .fork l r, xs =>
    let tail := xs.drop (lowCount l)
    .node (readIn l (xs.take (lowCount l))) (tail.headD 0) (readIn r tail.tail)

private lemma shape_post (s : Low Unit) (xs : List ℕ) : shape (readPost s xs) = s := by
  induction s generalizing xs <;> simp_all [readPost, shape]

private lemma shape_in (s : Low Unit) (xs : List ℕ) : shape (readIn s xs) = s := by
  induction s generalizing xs <;> simp_all [readIn, shape]

private lemma nodes_post (t : Tree) : lowCount (shape t) = t.post.length := by
  induction t <;> simp_all [shape, lowCount, Tree.post, Nat.add_assoc]

private lemma nodes_in (t : Tree) : lowCount (shape t) = t.inorder.length :=
  (nodes_post t).trans (StackGroups.post_perm_inorder t).length_eq

private lemma read_post (t : Tree) : readPost (shape t) t.post = t := by
  induction t with
  | empty => rfl
  | node l k r il ir =>
    simp [readPost, shape, Tree.post, nodes_post, List.append_assoc, il, ir]

private lemma read_in (t : Tree) : readIn (shape t) t.inorder = t := by
  induction t with
  | empty => rfl
  | node l k r il ir => simp [readIn, shape, Tree.inorder, nodes_in, il, ir]

private lemma post_read (s : Low Unit) (xs : List ℕ) (h : xs.length = lowCount s) :
    (readPost s xs).post = xs := by
  induction s generalizing xs with
  | tip => simpa [lowCount, readPost, Tree.post] using (List.length_eq_zero_iff.mp h).symm
  | fork l r il ir =>
    let tail := xs.drop (lowCount l)
    have hl : (xs.take (lowCount l)).length = lowCount l := by simp [h, lowCount]; omega
    have hr : (tail.take (lowCount r)).length = lowCount r := by simp [tail, h, lowCount]; omega
    have hk : (tail.drop (lowCount r)).length = 1 := by simp [tail, h, lowCount]
    obtain ⟨k, he⟩ := List.length_eq_one_iff.mp hk
    change (readPost l _).post ++ (readPost r _).post ++ [(tail.drop (lowCount r)).headD 0] = xs
    rw [il _ hl, ir _ hr, he, List.headD_cons, List.append_assoc, ← he, List.take_append_drop]
    exact List.take_append_drop _ _

private lemma in_read (s : Low Unit) (xs : List ℕ) (h : xs.length = lowCount s) :
    (readIn s xs).inorder = xs := by
  induction s generalizing xs with
  | tip => simpa [lowCount, readIn, Tree.inorder] using (List.length_eq_zero_iff.mp h).symm
  | fork l r il ir =>
    have hl : (xs.take (lowCount l)).length = lowCount l := by simp [h, lowCount]; omega
    have hr : (xs.drop (lowCount l)).length = lowCount r + 1 := by simp [h, lowCount]; omega
    cases ht : xs.drop (lowCount l) with
    | nil => simp [ht] at hr
    | cons k ys =>
      have hy : ys.length = lowCount r := by simpa [ht] using hr
      simp only [readIn, Tree.inorder, ht, List.headD_cons, List.tail_cons, il _ hl, ir _ hy]
      rw [← ht, List.take_append_drop]

private lemma readPost_ne {t : Tree} {xs : List ℕ} (h : t ≠ .empty) :
    readPost (shape t) xs ≠ .empty := by cases t <;> simp_all [shape, readPost]

private lemma readIn_ne {t : Tree} {xs : List ℕ} (h : t ≠ .empty) :
    readIn (shape t) xs ≠ .empty := by cases t <;> simp_all [shape, readIn]

private lemma empty_of_word {ss : List Tree} (proper : Proper ss) (e : lowWord ss = []) :
    ss = [] := by
  cases ss with
  | nil => rfl
  | cons t ss =>
    have ne := (proper t (.head _)).1
    cases t <;> simp_all [lowWord, Tree.post]

def emptyHead (p : Run c n) : Head c n :=
  ⟨(.empty, p.val), p.property.1, .nil, p.property.2.1, p.property.2.2,
    by simp [Cross, Tree.inorder]⟩

def emptyHeadEquiv (c n : ℕ) : Run c n ≃ {p : Head c n // p.val.1 = .empty} where
  toFun p := ⟨emptyHead p, rfl⟩
  invFun p := ⟨p.val.val.2, by simpa [p.property, Tree.inorder] using p.val.property.1,
    p.val.property.2.2.1, p.val.property.2.2.2.1⟩
  left_inv _ := rfl
  right_inv p := Subtype.ext (Subtype.ext (Prod.ext p.property.symm rfl))

private lemma head_zero (p : Head c 0) : p.val = (.empty, []) := by
  have h := List.perm_nil.mp p.property.1
  obtain ⟨e, w⟩ := List.append_eq_nil_iff.mp h
  refine Prod.ext ?_ (empty_of_word p.property.2.2.2.1 w)
  cases hh : p.val.1 <;> simp_all [Tree.inorder]

/-- Move the distinguished slot's labels from decreasing postorder to
increasing inorder. Restore the original shape and postorder when closing it. -/
def close (p : OpenNode c n) : Run c n :=
  finish p.val (readPost (shape p.val.val.1) p.val.val.1.inorder.reverse)
    (post_read _ _ (by simp [nodes_in])) (readPost_ne p.property)

private def openRun (p : Run c (n+1)) : OpenNode c (n+1) := by
  cases he : p.val with
  | nil =>
    have h := p.property.1.length_eq
    simp [he, lowWord] at h
  | cons t ts =>
    refine ⟨start p t (readIn (shape t) t.post.reverse) ts he
      (in_read _ _ (by simp [nodes_post])), ?_⟩
    change readIn (shape t) t.post.reverse ≠ .empty
    exact readIn_ne (p.property.2.2 t (he ▸ .head _)).1

def closeEquiv (c n : ℕ) : OpenNode c (n+1) ≃ Run c (n+1) where
  toFun := close
  invFun := openRun
  left_inv := by
    intro p
    apply Subtype.ext ∘ Subtype.ext
    change (readIn (shape (readPost (shape p.val.val.1) p.val.val.1.inorder.reverse))
      (readPost (shape p.val.val.1) p.val.val.1.inorder.reverse).post.reverse, p.val.val.2) = _
    rw [shape_post, post_read _ _ (by simp [nodes_in]), List.reverse_reverse, read_in]
  right_inv := by
    rintro ⟨xs, hp, hav, good⟩
    apply Subtype.ext
    cases xs with
    | nil =>
      have h := hp.length_eq
      simp [lowWord] at h
    | cons t ts =>
      change readPost (shape (readIn (shape t) t.post.reverse))
        (readIn (shape t) t.post.reverse).inorder.reverse :: ts = t :: ts
      rw [shape_in, in_read _ _ (by simp [nodes_post]), List.reverse_reverse, read_post]

lemma close_length (p : OpenNode c n) : (close p).val.length = p.val.val.2.length + 1 := rfl

def tag (p : Bool × OpenNode c (n+1)) : Head c (n+1) :=
  if p.1 then emptyHead (close p.2) else p.2.val

lemma tag_length (p : Bool × OpenNode c (n+1)) :
    (tag p).val.2.length = p.2.val.val.2.length + p.1.toNat := by
  obtain ⟨b, p⟩ := p
  cases b <;> simp [tag, emptyHead, close_length]

private def untag (p : Head c (n+1)) : Bool × OpenNode c (n+1) :=
  if he : p.val.1 = .empty then
    (true, (closeEquiv c n).symm ((emptyHeadEquiv c (n+1)).symm ⟨p, he⟩))
  else (false, ⟨p, he⟩)

def tagEquiv (c n : ℕ) : Bool × OpenNode c (n+1) ≃ Head c (n+1) where
  toFun := tag
  invFun := untag
  left_inv := by
    rintro ⟨b, p⟩
    cases b with
    | false => simp [untag, tag, p.property]
    | true =>
      simp only [untag, tag, ↓reduceIte, emptyHead, dite_true]
      change (true, (closeEquiv c n).symm ((closeEquiv c n) p)) = _
      rw [Equiv.symm_apply_apply]
  right_inv := by
    intro p
    by_cases h : p.val.1 = .empty
    · unfold untag
      rw [dite_eq_left h]
      let f := emptyHeadEquiv c (n+1)
      change (f ((closeEquiv c n) ((closeEquiv c n).symm (f.symm ⟨p, h⟩)))).val = p
      rw [Equiv.apply_symm_apply, Equiv.apply_symm_apply]
    · simp [untag, h, tag]

def zeroHead (c : ℕ) : Unit ≃ Head c 0 where
  toFun _ := emptyHead ⟨[], by simp [lowWord], .nil, by simp [Proper]⟩
  invFun _ := ()
  left_inv _ := rfl
  right_inv p := Subtype.ext (head_zero p).symm

end StackSingleGroupEquiv
