import GroupSequencing.ReflectedPathStatement

namespace GroupSequencing

private theorem alternating_bounds (ds : List ℕ) (bridge : ℕ) (positive : 0 < bridge)
    (decreasing : ds.Pairwise (· > ·)) (bounds : ∀ d ∈ ds, 0 < d ∧ d < bridge) :
    (alternatingVertices ds).Nodup ∧ ∀ x ∈ alternatingVertices ds, x < bridge := by
  induction ds generalizing bridge with
  | nil => simpa [alternatingVertices] using positive
  | cons a ds ih =>
    obtain ⟨a_pos, a_lt⟩ := bounds a (by simp)
    obtain ⟨below, ordered⟩ := List.pairwise_cons.mp decreasing
    obtain ⟨unique, bounded⟩ := ih a a_pos ordered (fun x hx =>
      ⟨(bounds x (by simp [hx])).1, below x hx⟩)
    have reflected := unique.map_on (f := (a - ·)) (by
      intro x hx y hy equal
      have := bounded x hx
      have := bounded y hy
      omega)
    constructor
    · apply List.nodup_cons.mpr
      refine ⟨?_, reflected⟩
      intro hz
      obtain ⟨x, hx, eq⟩ := List.mem_map.mp hz
      have := bounded x hx
      omega
    · intro x hx
      rcases List.mem_cons.mp hx with h | h
      · simpa [h] using positive
      · obtain ⟨y, _, rfl⟩ := List.mem_map.mp h
        omega

theorem reflectedPath : ReflectedPathStatement := by
  intro n bridge ds positive twice decreasing bounds
  obtain ⟨unique, bounded⟩ := alternating_bounds ds bridge positive decreasing bounds
  let vertices := alternatingVertices ds
  have shifted : (vertices.reverse.map (bridge + ·)).Nodup :=
    (List.nodup_reverse.mpr unique).map_on (by intros; omega)
  have apart : (vertices ++ vertices.reverse.map (bridge + ·)).Nodup := by
    apply List.nodup_append'.mpr
    refine ⟨unique, shifted, ?_⟩
    intro x hx hx'
    obtain ⟨y, _, rfl⟩ := List.mem_map.mp hx'
    have := bounded _ hx
    omega
  have inside (x : ℕ) (hx : x ∈ vertices ++ vertices.reverse.map (bridge + ·)) : x < n := by
    rcases List.mem_append.mp hx with h | h
    · have := bounded x h
      omega
    · obtain ⟨y, hy, rfl⟩ := List.mem_map.mp h
      have := bounded y (List.mem_reverse.mp hy)
      omega
  apply apart.map_on
  intro x hx y hy equal
  have hval := congrArg ZMod.val equal
  simpa only [ZMod.val_natCast_of_lt (inside x hx), ZMod.val_natCast_of_lt (inside y hy)] using hval

#print axioms reflectedPath

end GroupSequencing
