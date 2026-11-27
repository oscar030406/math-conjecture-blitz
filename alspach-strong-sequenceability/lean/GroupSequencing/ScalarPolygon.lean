import GroupSequencing.ScalarPolygonStatement

namespace GroupSequencing

theorem scalarPolygon : ScalarPolygonStatement := by
  intro F I _ m ζ seed primitive nonzero distinct
  rintro ⟨i, j⟩ ⟨i', j'⟩ equal
  change ζ ^ (j : ℕ) * seed i = ζ ^ (j' : ℕ) * seed i' at equal
  have rowPower (k : ℕ) : (ζ ^ k) ^ m = 1 := by
    rw [pow_right_comm ζ k m, primitive.pow_eq_one, one_pow]
  have labels := congrArg (fun x : F => x ^ m) equal
  simp only [mul_pow, rowPower, one_mul] at labels
  obtain rfl := distinct labels
  have exponents := primitive.pow_inj j.isLt j'.isLt (mul_right_cancel₀ (nonzero _) equal)
  exact Prod.ext rfl (Fin.ext exponents)

#print axioms scalarPolygon

end GroupSequencing
