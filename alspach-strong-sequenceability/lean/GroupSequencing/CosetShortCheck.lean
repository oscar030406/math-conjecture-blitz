import GroupSequencing.CosetShortCheckStatement

namespace GroupSequencing

theorem cosetShortCheck : CosetShortCheckStatement := by
  intro G Q _ _ f c xs _ hbound himage hcheck u b v he hb hproper hzero
  have hconstant : ∀ y ∈ b.map f, y = c := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
    exact himage x (by simp [he, hx])
  have hsum : f b.sum = b.length • c := by
    rw [map_list_sum, List.eq_replicate_of_mem hconstant, List.sum_replicate, List.length_map]
  have hdvd : addOrderOf c ∣ b.length :=
    addOrderOf_dvd_iff_nsmul_eq_zero.mpr (by rw [← hsum, hzero, map_zero])
  have hlength : xs.length = u.length + b.length + v.length := by
    simp [he, Nat.add_assoc]
  have houtside : 0 < u.length ∨ 0 < v.length := by
    simpa only [List.length_pos_iff] using hproper
  have hlt : b.length < 2 * addOrderOf c := by omega
  have hq := Nat.eq_of_dvd_of_lt_two_mul (List.length_pos_iff.mpr hb).ne' hdvd hlt
  exact hcheck u b v he hq hproper hzero

#print axioms cosetShortCheck

end GroupSequencing
