import GroupSequencing.FiberAssignmentStatement

namespace GroupSequencing

theorem fiberAssignment : FiberAssignmentStatement := by
  intro A J _ _ n choices constraints forbidden
  classical
  induction n with
  | zero =>
    intro _ _
    exact ⟨fun _ => default, by simp⟩
  | succ n ih =>
    intro room earlier
    obtain ⟨x, hx⟩ := ih
      (fun i hi => room i (Nat.lt_succ_of_lt hi))
      (fun i hi => earlier i (Nat.lt_succ_of_lt hi))
    let blocked := (constraints n).image (fun j => forbidden n j x)
    have small : blocked.card < (choices n).card :=
      lt_of_le_of_lt Finset.card_image_le (room n (Nat.lt_succ_self n))
    obtain ⟨a, ha, free⟩ := Finset.exists_mem_notMem_of_card_lt_card small
    let y := Function.update x n a
    have old (i : ℕ) (hi : i < n) : y i = x i := by
      simp [y, Function.update_of_ne (Nat.ne_of_lt hi)]
    refine ⟨y, ?_⟩
    intro i hi
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with h | h
    · obtain ⟨belongs, avoids⟩ := hx i h
      refine ⟨by simpa only [old i h] using belongs, ?_⟩
      intro j hj
      rw [old i h, earlier i hi j hj y x (fun t ht => old t (lt_trans ht h))]
      exact avoids j hj
    · subst i
      have last : y n = a := by simp [y]
      refine ⟨by simpa only [last] using ha, ?_⟩
      intro j hj
      rw [last, earlier n (Nat.lt_succ_self n) j hj y x old]
      intro clash
      apply free
      exact Finset.mem_image.mpr ⟨j, hj, clash.symm⟩

end GroupSequencing
