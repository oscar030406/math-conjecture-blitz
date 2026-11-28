import GroupSequencing.OppositeIntersectionsStatement

namespace GroupSequencing

theorem oppositeIntersections : OppositeIntersectionsStatement := by
  intro R bound bounded moves
  have descend : ∀ weight i j, i * (bound + 1) + (bound - j) = weight → ¬ R i j := by
    intro weight
    induction weight using Nat.strong_induction_on with
    | _ weight ih =>
      intro i j hw mark
      obtain ⟨i', j', left, right, direction⟩ := moves i j mark
      rcases direction with ⟨_, up⟩ | ⟨down, _⟩
      · have hj := bounded i j' right
        exact ih (i * (bound + 1) + (bound - j')) (by omega) i j' rfl right
      · have hi : i' * (bound + 1) < i * (bound + 1) :=
          Nat.mul_lt_mul_of_pos_right down (by omega)
        exact ih (i' * (bound + 1) + (bound - j)) (by omega) i' j rfl left
  exact fun i j => descend _ i j rfl

end GroupSequencing
