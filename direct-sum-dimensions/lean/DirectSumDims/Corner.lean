import DirectSumDims.Statements
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Prod

/-!
# Proposition 5.1 and the corner lemma

A point of `S ⊆ X₁ × X₂` whose row and column contain other points of `S` has no neighbor in any
product class, so `S` is not DS-shattered (Lemma 2.2). Every three points of the `2 × 2` grid
contain such a corner.
-/

namespace DirectSumDims

/-- Lemma 2.2 for the DS dimension. -/
theorem not_shatters_of_corner {X₁ X₂ Y₁ Y₂ : Type*} (F : Set (X₁ → Y₁)) (G : Set (X₂ → Y₂))
    (S : Finset (X₁ × X₂)) {u u' : X₁} {v v' : X₂} (hu : u ≠ u') (hv : v ≠ v')
    (h1 : (u, v) ∈ S) (h2 : (u, v') ∈ S) (h3 : (u', v) ∈ S) : ¬ DSShatters (prod F G) S := by
  rintro ⟨P, ⟨⟨p, hp⟩, hcube⟩, hreal⟩
  obtain ⟨q, hq, hne, hagree⟩ := hcube p hp (u, v) h1
  obtain ⟨hp', ⟨f, -, g, -, hfg⟩, hpS⟩ := hreal p hp
  obtain ⟨hq', ⟨f', -, g', -, hfg'⟩, hqS⟩ := hreal q hq
  have e2 := hagree (u, v') h2 fun h => hv (congrArg Prod.snd h).symm
  have e3 := hagree (u', v) h3 fun h => hu (congrArg Prod.fst h).symm
  rw [← hpS _ h2, ← hqS _ h2, hfg, hfg'] at e2
  rw [← hpS _ h3, ← hqS _ h3, hfg, hfg'] at e3
  apply hne
  rw [← hpS _ h1, ← hqS _ h1, hfg, hfg']
  simp only [Prod.mk.injEq] at e2 e3 ⊢
  exact ⟨e2.1, e3.2⟩

/-- Every set of three or more points of the `2 × 2` grid contains a corner. -/
theorem grid_corner : ∀ S : Finset (Fin 2 × Fin 2), 2 < S.card →
    ∃ u u' : Fin 2, ∃ v v' : Fin 2, u ≠ u' ∧ v ≠ v' ∧ (u, v) ∈ S ∧ (u, v') ∈ S ∧ (u', v) ∈ S := by
  decide

theorem cornerTheorem : CornerStatement := by
  refine ⟨⟨Finset.univ, rfl, Finset.univ, ⟨Finset.univ_nonempty, ?_⟩, ?_⟩, ?_⟩
  · intro p _ x _
    have flip : ∀ a : Fin 2, (if a = 0 then 1 else 0 : Fin 2) ≠ a := by decide
    refine ⟨Function.update p x (if p x = 0 then 1 else 0), Finset.mem_univ _, ?_, ?_⟩
    · simpa using flip (p x)
    · intro z _ hz
      exact Function.update_of_ne hz _ _
  · intro p _
    exact ⟨p, Set.mem_univ _, fun _ _ => rfl⟩
  · intro S hS
    by_contra hcard
    obtain ⟨u, u', v, v', hu, hv, h1, h2, h3⟩ := grid_corner S (by omega)
    exact not_shatters_of_corner cube2 cube2 S hu hv h1 h2 h3 hS

end DirectSumDims
