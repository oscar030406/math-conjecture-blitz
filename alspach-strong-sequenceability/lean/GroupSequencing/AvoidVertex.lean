import GroupSequencing.AvoidVertexStatement

namespace GroupSequencing

theorem avoidVertex : AvoidVertexStatement := by
  intro G _ l a b r hab hdistinct i hi
  have middle (x y : G) :
      ((l ++ x :: y :: r).take (l.length + 1)).sum = l.sum + x := by
    rw [List.take_length_add_append]
    simp
  by_cases hbefore : i ≤ l.length
  · have hbound : l.length + 1 ≤ (l ++ a :: b :: r).length := by
      simp only [List.length_append, List.length_cons]
      omega
    have hne := hdistinct i (l.length + 1) (by omega) hbound
    simpa only [middle, List.take_append_of_le_length hbefore] using hne
  by_cases hat : i = l.length + 1
  · subst i
    rw [middle]
    exact fun heq => hab (add_left_cancel heq).symm
  have hbound : i ≤ (l ++ a :: b :: r).length := by
    simpa only [List.length_append, List.length_cons] using hi
  have hne := (hdistinct (l.length + 1) i (by omega) hbound).symm
  rw [middle] at hne
  have hsums : ((l ++ b :: a :: r).take i).sum = ((l ++ a :: b :: r).take i).sum := by
    obtain ⟨j, hj⟩ : ∃ j : ℕ, i = l.length + (j + 2) := ⟨i - (l.length + 2), by omega⟩
    rw [hj]
    simp only [List.take_length_add_append, List.take_succ_cons, List.sum_append, List.sum_cons]
    rw [add_left_comm b a]
  rw [hsums]
  exact hne

#print axioms avoidVertex

end GroupSequencing
