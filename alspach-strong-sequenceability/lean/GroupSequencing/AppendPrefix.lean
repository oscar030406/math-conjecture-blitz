import GroupSequencing.AppendPrefixStatement

namespace GroupSequencing

theorem appendDistinctPrefixSums : AppendPrefixStatement := by
  intro G _ xs d hdistinct hnew i j hij hj
  have hlength : (xs ++ [d]).length = xs.length + 1 := by simp
  have hi : i ≤ xs.length := by omega
  rw [List.take_append_of_le_length hi]
  by_cases hle : j ≤ xs.length
  · rw [List.take_append_of_le_length hle]
    exact hdistinct i j hij hle
  · have hfull : (xs ++ [d]).length ≤ j := by omega
    rw [List.take_of_length_le hfull, List.sum_append, List.sum_singleton]
    exact hnew i hi

#print axioms appendDistinctPrefixSums

end GroupSequencing
