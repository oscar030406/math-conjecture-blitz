import GroupSequencing.BinaryFiveStatement

/-!
The mathematical reductions behind the binary certificate.
The certificate data are checked separately by `binary_five_verify.py`.
-/

namespace BinaryFive

open Finset

variable {G : Type*} [AddCommGroup G]

theorem goodOrder_map (e : G ≃+ G) {xs : List G} (h : GoodOrder xs) :
    GoodOrder (xs.map e) := by
  intro i n hpos hend hproper
  simp only [List.length_map] at hend hproper
  have hsum := h i n hpos hend hproper
  rw [← List.map_drop, ← List.map_take, ← map_list_sum]
  simpa using hsum

variable [DecidableEq G]

theorem sequenceable_pullback (e : G ≃+ G) {A : Finset G}
    (h : Sequenceable (A.image e)) : Sequenceable A := by
  obtain ⟨xs, hnodup, hset, hgood⟩ := h
  refine ⟨xs.map e.symm, hnodup.map e.symm.injective, ?_, goodOrder_map e.symm hgood⟩
  ext a
  simp only [List.mem_toFinset, List.mem_map]
  constructor
  · rintro ⟨b, hb, rfl⟩
    have hb' : b ∈ A.image e := hset ▸ List.mem_toFinset.mpr hb
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hb'
    simpa using hx
  · intro ha
    have ha' := mem_image_of_mem (⇑e) ha
    rw [← hset] at ha'
    exact ⟨e a, List.mem_toFinset.mp ha', e.symm_apply_apply a⟩

/-- Verifying the outgoing extensions of representatives covers an entire layer. -/
theorem coverByExtensions (U : Finset G) (N : ℕ) (R : ℕ → Finset G → Prop)
    (preserved : ∀ e : G ≃+ G, U.image e = U)
    (base : R 0 ∅)
    (extend : ∀ n < N, ∀ B : Finset G, R n B → ∀ b ∈ U, b ∉ B →
      ∃ e : G ≃+ G, R (n + 1) ((insert b B).image e)) :
    ∀ A : Finset G, A ⊆ U → A.card ≤ N →
      ∃ e : G ≃+ G, R A.card (A.image e) := by
  intro A
  induction A using Finset.induction_on with
  | empty =>
      intro _ _
      exact ⟨AddEquiv.refl G, by simpa using base⟩
  | @insert a A ha ih =>
      intro hU hN
      have hcard : (insert a A).card = A.card + 1 := card_insert_of_notMem ha
      obtain ⟨f, hf⟩ := ih (subset_trans (subset_insert a A) hU) (by omega)
      have hfa : f a ∈ U := by
        rw [← preserved f]
        exact mem_image_of_mem f (hU (mem_insert_self a A))
      have hfa' : f a ∉ A.image f := by
        intro h
        obtain ⟨a', ha', h'⟩ := mem_image.mp h
        exact ha (f.injective h' ▸ ha')
      obtain ⟨g, hg⟩ := extend A.card (by omega) (A.image f) hf (f a) hfa hfa'
      refine ⟨f.trans g, ?_⟩
      change R (insert a A).card ((insert a A).image (g ∘ f))
      rw [hcard, ← image_image, image_insert]
      exact hg

/-- Witnesses for the representatives and their complements suffice. -/
theorem sequenceableByExtensions : SequenceableByExtensionsStatement := by
  intro G _ _ U N R bound preserved base extend orders A hA
  by_cases hN : A.card ≤ N
  · obtain ⟨e, he⟩ := coverByExtensions U N R preserved base extend A hA hN
    exact sequenceable_pullback e (orders _ _ he).1
  · have hCcard : (U \ A).card ≤ N := by
      rw [card_sdiff_of_subset hA]
      omega
    obtain ⟨e, he⟩ := coverByExtensions U N R preserved base extend (U \ A) sdiff_subset hCcard
    have hAA : U \ (U \ A) = A := by
      ext x
      simp only [mem_sdiff]
      constructor
      · rintro ⟨hx, hn⟩
        by_contra ha
        exact hn ⟨hx, ha⟩
      · intro ha
        exact ⟨hA ha, fun h => h.2 ha⟩
    have hmap : A.image e = U \ (U \ A).image e := by
      nth_rw 1 [← hAA]
      rw [image_sdiff _ _ e.injective, preserved e]
    exact sequenceable_pullback e (hmap ▸ (orders _ _ he).2)

#print axioms sequenceableByExtensions

end BinaryFive
