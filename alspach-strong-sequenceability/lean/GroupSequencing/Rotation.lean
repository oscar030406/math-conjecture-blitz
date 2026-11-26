import GroupSequencing.RotationStatement

namespace GroupSequencing

variable {G : Type*} [AddCommGroup G]

private theorem sequencing_of_zero_sum {xs : List G}
    (hz : xs.sum = 0) (hs : Valid xs) : Sequencing xs := by
  intro u b v h hb hp
  by_cases hu : u = []
  · subst u
    simp only [List.nil_append] at h
    have hv : v ≠ [] := hp.resolve_left (fun H => H rfl)
    have hn := hs b v [] (by simpa using h) hb hv
    intro hzero
    apply hn
    simpa [h, List.sum_append, hzero] using hz
  · exact hs u b v h hu hb

/-- Move the first term to the end of a zero-sum sequencing. -/
private theorem rotate_one {a : G} {xs : List G}
    (hz : (a :: xs).sum = 0) (hs : Sequencing (a :: xs)) :
    Sequencing (xs ++ [a]) := by
  intro u b v h hb hp
  rcases List.eq_nil_or_concat' v with rfl | ⟨w, c, rfl⟩
  · have hu : u ≠ [] := hp.resolve_right (fun H => H rfl)
    obtain ⟨w, c, rfl⟩ := (List.eq_nil_or_concat' b).resolve_left hb
    have heq : xs ++ [a] = (u ++ w) ++ [c] := by simpa using h
    have hx : xs = u ++ w := List.append_inj_left' heq (by simp)
    have hn := hs [a] u w (by simp [hx]) hu (Or.inl (by simp))
    have ht : (xs ++ [a]).sum = 0 := by simpa [List.sum_append, add_comm] using hz
    intro hzero
    apply hn
    simpa [h, List.sum_append, hzero] using ht
  · have heq : xs ++ [a] = ((u ++ b) ++ w) ++ [c] := by simpa [List.append_assoc] using h
    have hx : xs = (u ++ b) ++ w := List.append_inj_left' heq (by simp)
    exact hs (a :: u) b w (by simp [hx]) hb (Or.inl (by simp))

private theorem rotate_at_cut (l r : List G)
    (hz : (l ++ r).sum = 0) (hs : Sequencing (l ++ r)) : Sequencing (r ++ l) := by
  induction l generalizing r with
  | nil => simpa using hs
  | cons a l ih =>
    have hstep := rotate_one (xs := l ++ r) hz hs
    have hz' : (l ++ (r ++ [a])).sum = 0 := by
      simpa [List.sum_append, add_assoc, add_comm, add_left_comm] using hz
    have hr := ih (r ++ [a]) hz' (by simpa [List.append_assoc] using hstep)
    simpa [List.append_assoc] using hr

theorem deleteAtCut : DeleteAtCutStatement := by
  intro G _ l r x hz hs
  have hrot := rotate_at_cut (l ++ [x]) r hz (sequencing_of_zero_sum hz hs)
  intro u b v h hb
  apply hrot u b (v ++ [x]) _ hb (Or.inr (by simp))
  calc
    r ++ (l ++ [x]) = (r ++ l) ++ [x] := (List.append_assoc ..).symm
    _ = u ++ b ++ (v ++ [x]) := by simp [h, List.append_assoc]

#print axioms deleteAtCut

end GroupSequencing
