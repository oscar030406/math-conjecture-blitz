import GroupSequencing.BinaryLiftStatement
import Mathlib.Tactic.Abel

namespace GroupSequencing.BinaryLift

theorem freshEdge : FreshEdgeStatement := by
  intro G _ _ W U T v hsize
  let back (s : Finset G) := s.image (fun y => y - v)
  have hback (s : Finset G) : (back s).card ≤ s.card := Finset.card_image_le
  have hcard : ((U ∪ back U) ∪ back T).card ≤ 2 * U.card + T.card := by
    have h₁ := Finset.card_union_le U (back U)
    have h₂ := Finset.card_union_le (U ∪ back U) (back T)
    have h₃ := hback U
    have h₄ := hback T
    omega
  obtain ⟨u, huW, hu⟩ := Finset.exists_mem_notMem_of_card_lt_card (lt_of_le_of_lt hcard hsize)
  have hmem (s : Finset G) (h : u + v ∈ s) : u ∈ back s := by
    apply Finset.mem_image.mpr
    exact ⟨u + v, h, by simp⟩
  refine ⟨u, huW, ?_, ?_, ?_⟩
  · intro h
    exact hu (Finset.mem_union_left _ (Finset.mem_union_left _ h))
  · intro h
    exact hu (Finset.mem_union_left _ (Finset.mem_union_right _ (hmem U h)))
  · intro h
    exact hu (Finset.mem_union_right _ (hmem T h))

theorem disjointEdges : DisjointEdgesStatement := by
  intro G _ _ W T colors
  induction colors using Finset.induction_on with
  | empty =>
    intro _ _
    exact ⟨fun _ => 0, by simp, by simp⟩
  | @insert v colors hv ih =>
    intro hnz hsize
    have hroom : 4 * colors.card + T.card < W.card := by
      simpa [Finset.card_insert_of_notMem hv] using hsize
    have hsmall : 4 * (colors.card - 1) + T.card < W.card := by omega
    obtain ⟨base, hb, hd⟩ := ih (fun w hw => hnz w (Finset.mem_insert_of_mem hw)) hsmall
    let used := colors.image base ∪ colors.image (fun w => base w + w)
    have hused : used.card ≤ 2 * colors.card := by
      have h₁ : (colors.image base).card ≤ colors.card := Finset.card_image_le
      have h₂ : (colors.image (fun w => base w + w)).card ≤ colors.card := Finset.card_image_le
      have h₃ := Finset.card_union_le (colors.image base) (colors.image (fun w => base w + w))
      dsimp [used]
      omega
    obtain ⟨u, huW, hu, huv, hT⟩ := freshEdge W used T v (by omega)
    have he (w : G) (hw : w ∈ colors) : Disjoint (edge u v) (edge (base w) w) := by
      apply Finset.disjoint_left.mpr
      intro t ht htw
      have htUsed : t ∈ used := by
        rcases (show t = base w ∨ t = base w + w by simpa [edge] using htw) with h | h
        · rw [h]
          exact Finset.mem_union_left _ (Finset.mem_image_of_mem base hw)
        · rw [h]
          exact Finset.mem_union_right _ (Finset.mem_image_of_mem (fun i => base i + i) hw)
      rcases (show t = u ∨ t = u + v by simpa [edge] using ht) with h | h
      · exact hu (h ▸ htUsed)
      · exact huv (h ▸ htUsed)
    let newBase (w : G) := if w = v then u else base w
    have hnew : newBase v = u := by simp [newBase]
    have hold {w : G} (hw : w ∈ colors) : newBase w = base w := by
      have hne : w ≠ v := fun e => hv (e ▸ hw)
      simp [newBase, hne]
    refine ⟨newBase, ?_, ?_⟩
    · intro w hw
      by_cases hwv : w = v
      · rw [hwv, hnew]
        refine ⟨huW, hT, ?_⟩
        intro h
        have heq : u + v = u + 0 := by simpa using h.symm
        exact hnz v (Finset.mem_insert_self _ _) (add_left_cancel heq)
      · have hw' := (Finset.mem_insert.mp hw).resolve_left hwv
        rw [hold hw']
        exact hb w hw'
    · intro w hw y hy hne
      by_cases hwv : w = v
      · have hyv : y ≠ v := fun h => hne (hwv.trans h.symm)
        have hy' := (Finset.mem_insert.mp hy).resolve_left hyv
        rw [hwv, hnew, hold hy']
        exact he y hy'
      · have hw' := (Finset.mem_insert.mp hw).resolve_left hwv
        by_cases hyv : y = v
        · rw [hyv, hold hw', hnew]
          exact (he w hw').symm
        · have hy' := (Finset.mem_insert.mp hy).resolve_left hyv
          rw [hold hw', hold hy']
          exact hd w hw' y hy' hne

theorem fiberPair : FiberPairStatement := by
  intro G Q _ _ π z x d avoid hx hd hπ
  have hdistinct : z + x ≠ z + (x + d) := by
    intro h
    have he : x + 0 = x + d := by simpa using (add_left_cancel h)
    exact hd (add_left_cancel he).symm
  by_cases h : z + x = avoid
  · refine ⟨x + d, x, Or.inr ⟨rfl, rfl⟩, ?_, ?_, ?_⟩
    · exact fun h' => hdistinct (h.trans h'.symm)
    · simp [map_add, hπ]
    · calc
        (z + (x + d)) + x = z + (x + x) + d := by abel
        _ = z + d := by rw [hx, add_zero]
  · refine ⟨x, x + d, Or.inl ⟨rfl, rfl⟩, h, map_add _ _ _, ?_⟩
    calc
      (z + x) + (x + d) = z + (x + x) + d := by abel
      _ = z + d := by rw [hx, add_zero]

#print axioms freshEdge
#print axioms disjointEdges
#print axioms fiberPair

end GroupSequencing.BinaryLift
