namespace StackDecorations


/-- An ordered binary tree carrying a value at each external leaf. -/
inductive Low (α : Type) where
  | tip (label : α)
  | fork (left right : Low α)

def marks : Low Nat → Nat
  | .tip k => k
  | .fork l r => marks l + marks r

def lowCount {α : Type} : Low α → Nat
  | .tip _ => 0
  | .fork l r => lowCount l + lowCount r + 1

def outline {α : Type} : Low (List α) → Low Nat
  | .tip xs => .tip xs.length
  | .fork l r => .fork (outline l) (outline r)

def entries {α : Type} : Low (List α) → List α
  | .tip xs => xs
  | .fork l r => entries l ++ entries r

/-- Distribute an ordered list of children according to the external leaf marks. -/
def fill {α : Type} : Low Nat → List α → Low (List α)
  | .tip _, xs => .tip xs
  | .fork l r, xs => .fork (fill l (xs.take (marks l))) (fill r (xs.drop (marks l)))

/-- The total number of children is the sum over all external leaves. -/
theorem entries_length {α : Type} (t : Low (List α)) :
    (entries t).length = marks (outline t) := by
  induction t with
  | tip xs => rfl
  | fork l r il ir => simp [entries, marks, outline, il, ir]

theorem entries_fill {α : Type} (t : Low Nat) (xs : List α) : entries (fill t xs) = xs := by
  induction t generalizing xs with
  | tip => rfl
  | fork l r il ir => simp [fill, entries, il, ir]

/-- Every external-leaf allocation, including the empty low tree, is recovered. -/
theorem fill_read {α : Type} (t : Low (List α)) :
    fill (outline t) (entries t) = t := by
  induction t with
  | tip => rfl
  | fork l r il ir =>
    simp [outline, entries, fill, ← entries_length, il, ir]

/-- With the prescribed arity, both the marks and the exact ordering survive. -/
theorem read_fill {α : Type} (t : Low Nat) (xs : List α) (h : xs.length = marks t) :
    outline (fill t xs) = t ∧ entries (fill t xs) = xs := by
  refine ⟨?_, entries_fill t xs⟩
  induction t generalizing xs with
  | tip k => simp [fill, outline, marks] at h ⊢; exact h
  | fork l r il ir =>
    have hl : (xs.take (marks l)).length = marks l := by simp [h, marks]
    have hr : (xs.drop (marks l)).length = marks r := by simp [h, marks]
    simp [fill, outline, il _ hl, ir _ hr]

end StackDecorations
