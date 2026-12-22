import DirectSumDims.Statements
import Mathlib.Data.Fintype.Powerset

/-!
# Example 5.5

The product of `F = {0,1}³ ∖ {011, 100}` and `G = {0,1}³ ∖ {001, 110}` DS-shatters the diagonal
of `{0,1,2}²` through 24 pairs `(f, g)`. For binary classes a pseudo-cube on `S` realizes every
pattern on `S`, which bounds the DS dimensions of `F`, `G` and their pinned subclasses.
-/

namespace DirectSumDims

instance (f : Fin 3 → Fin 2) : Decidable (f ∈ exF) :=
  inferInstanceAs (Decidable (f ≠ ![0, 1, 1] ∧ f ≠ ![1, 0, 0]))

instance (g : Fin 3 → Fin 2) : Decidable (g ∈ exG) :=
  inferInstanceAs (Decidable (g ≠ ![0, 0, 1] ∧ g ≠ ![1, 1, 0]))

instance (H : Set (Fin 3 → Fin 2)) [∀ f, Decidable (f ∈ H)] (w : Fin 3) (c : Fin 2)
    (f : Fin 3 → Fin 2) : Decidable (f ∈ pin H w c) :=
  inferInstanceAs (Decidable (f ∈ H ∧ f w = c))

/-- The 24 pairs `(f, g)` with `λ(f) ≠ λ(g)` of Example 5.5. -/
def pairs : List ((Fin 3 → Fin 2) × (Fin 3 → Fin 2)) :=
  [(![0, 0, 0], ![0, 0, 0]), (![0, 0, 0], ![0, 1, 1]), (![0, 0, 0], ![1, 0, 0]),
   (![0, 0, 0], ![1, 1, 1]), (![1, 1, 1], ![0, 0, 0]), (![1, 1, 1], ![0, 1, 1]),
   (![1, 1, 1], ![1, 0, 0]), (![1, 1, 1], ![1, 1, 1]), (![0, 0, 1], ![0, 0, 0]),
   (![0, 0, 1], ![0, 1, 0]), (![0, 0, 1], ![1, 0, 1]), (![0, 0, 1], ![1, 1, 1]),
   (![1, 1, 0], ![0, 0, 0]), (![1, 1, 0], ![0, 1, 0]), (![1, 1, 0], ![1, 0, 1]),
   (![1, 1, 0], ![1, 1, 1]), (![0, 1, 0], ![0, 1, 0]), (![0, 1, 0], ![0, 1, 1]),
   (![0, 1, 0], ![1, 0, 0]), (![0, 1, 0], ![1, 0, 1]), (![1, 0, 1], ![0, 1, 0]),
   (![1, 0, 1], ![0, 1, 1]), (![1, 0, 1], ![1, 0, 0]), (![1, 0, 1], ![1, 0, 1])]

theorem pairs_mem : ∀ fg ∈ pairs, fg.1 ∈ exF ∧ fg.2 ∈ exG := by decide

/-- Every pair has, at every diagonal point `(i, i)`, a partner that changes the label there and
keeps the labels at the other two diagonal points. -/
theorem pairs_cube : ∀ fg ∈ pairs, ∀ i : Fin 3, ∃ fg' ∈ pairs,
    (fg'.1 i, fg'.2 i) ≠ (fg.1 i, fg.2 i) ∧
      ∀ j : Fin 3, j ≠ i → (fg'.1 j, fg'.2 j) = (fg.1 j, fg.2 j) := by
  decide

theorem mem_diagonal {z : Fin 3 × Fin 3} (hz : z ∈ ({(0, 0), (1, 1), (2, 2)} : Finset _)) :
    ∃ j : Fin 3, z = (j, j) := by
  simp only [Finset.mem_insert, Finset.mem_singleton] at hz
  rcases hz with rfl | rfl | rfl <;> exact ⟨_, rfl⟩

theorem diagonal_shattered : DSShatters (prod exF exG) {(0, 0), (1, 1), (2, 2)} := by
  classical
  let toFun : (Fin 3 → Fin 2) × (Fin 3 → Fin 2) → Fin 3 × Fin 3 → Fin 2 × Fin 2 :=
    fun fg s => (fg.1 s.1, fg.2 s.2)
  have mem : ∀ p, p ∈ (pairs.map toFun).toFinset ↔ ∃ fg ∈ pairs, toFun fg = p := by
    intro p
    simp only [List.mem_toFinset, List.mem_map]
  refine ⟨(pairs.map toFun).toFinset, ⟨⟨toFun (![0, 0, 0], ![0, 0, 0]),
    (mem _).2 ⟨_, by decide, rfl⟩⟩, ?_⟩, ?_⟩
  · intro p hp x hx
    obtain ⟨fg, hfg, rfl⟩ := (mem p).1 hp
    obtain ⟨i, rfl⟩ := mem_diagonal hx
    obtain ⟨fg', hfg', hne, hagree⟩ := pairs_cube fg hfg i
    refine ⟨toFun fg', (mem _).2 ⟨fg', hfg', rfl⟩, hne, fun z hz hzi => ?_⟩
    obtain ⟨j, rfl⟩ := mem_diagonal hz
    exact hagree j fun h => hzi (by rw [h])
  · intro p hp
    obtain ⟨fg, hfg, rfl⟩ := (mem p).1 hp
    exact ⟨toFun fg, ⟨fg.1, (pairs_mem fg hfg).1, fg.2, (pairs_mem fg hfg).2, fun _ => rfl⟩,
      fun _ _ => rfl⟩

theorem fin2_cases : ∀ a b c : Fin 2, a ≠ b → b ≠ c → a = c := by decide

/-- A binary class that DS-shatters `S` realizes every pattern on `S`. -/
theorem realizes_of_shatters {X : Type*} [DecidableEq X] {H : Set (X → Fin 2)} {S : Finset X}
    (hS : DSShatters H S) (t : X → Fin 2) : ∃ h ∈ H, ∀ x ∈ S, h x = t x := by
  obtain ⟨P, ⟨hne, hcube⟩, hreal⟩ := hS
  suffices key : ∀ T : Finset X, T ⊆ S → ∃ p ∈ P, ∀ x ∈ T, p x = t x by
    obtain ⟨p, hp, hpt⟩ := key S subset_rfl
    obtain ⟨h, hH, hh⟩ := hreal p hp
    exact ⟨h, hH, fun x hx => (hh x hx).trans (hpt x hx)⟩
  intro T
  induction T using Finset.induction_on with
  | empty =>
    intro _
    obtain ⟨p, hp⟩ := hne
    exact ⟨p, hp, by simp⟩
  | @insert x T hxT ih =>
    intro hsub
    obtain ⟨p, hp, hpt⟩ := ih ((Finset.subset_insert x T).trans hsub)
    by_cases hpx : p x = t x
    · refine ⟨p, hp, fun z hz => ?_⟩
      rcases Finset.mem_insert.mp hz with rfl | hz
      · exact hpx
      · exact hpt z hz
    · obtain ⟨q, hq, hqx, hqz⟩ := hcube p hp x (hsub (Finset.mem_insert_self x T))
      refine ⟨q, hq, fun z hz => ?_⟩
      rcases Finset.mem_insert.mp hz with rfl | hz
      · exact fin2_cases _ _ _ hqx hpx
      · rw [hqz z (hsub (Finset.mem_insert_of_mem hz)) fun h => hxT (h ▸ hz)]
        exact hpt z hz

theorem card_le_two {H : Set (Fin 3 → Fin 2)} (t : Fin 3 → Fin 2) (ht : t ∉ H) :
    ∀ S, DSShatters H S → S.card ≤ 2 := by
  intro S hS
  by_contra hc
  have hle := Finset.card_le_univ S
  simp only [Fintype.card_fin] at hle
  have huniv : S = Finset.univ := Finset.eq_univ_of_card S (by simp; omega)
  obtain ⟨h, hH, hh⟩ := realizes_of_shatters hS t
  have : h = t := funext fun x => hh x (huniv ▸ Finset.mem_univ x)
  exact ht (this ▸ hH)

theorem exF_pin_table : ∀ w : Fin 3, ∀ c : Fin 2, ∀ S : Finset (Fin 3), 2 ≤ S.card →
    ∃ t : Fin 3 → Fin 2, ∀ f : Fin 3 → Fin 2, f ∈ pin exF w c → ∃ x ∈ S, f x ≠ t x := by
  decide

theorem exG_pin_table : ∀ w : Fin 3, ∀ c : Fin 2, ∀ S : Finset (Fin 3), 2 ≤ S.card →
    ∃ t : Fin 3 → Fin 2, ∀ g : Fin 3 → Fin 2, g ∈ pin exG w c → ∃ x ∈ S, g x ≠ t x := by
  decide

theorem pin_card_le_one {H : Set (Fin 3 → Fin 2)} {w : Fin 3} {c : Fin 2}
    (table : ∀ S : Finset (Fin 3), 2 ≤ S.card →
      ∃ t : Fin 3 → Fin 2, ∀ f : Fin 3 → Fin 2, f ∈ pin H w c → ∃ x ∈ S, f x ≠ t x)
    (S : Finset (Fin 3)) (hS : DSShatters (pin H w c) S) : S.card ≤ 1 := by
  by_contra hc
  obtain ⟨t, ht⟩ := table S (by omega)
  obtain ⟨h, hH, hh⟩ := realizes_of_shatters hS t
  obtain ⟨x, hx, hne⟩ := ht h hH
  exact hne (hh x hx)

theorem diagonalTheorem : DiagonalStatement :=
  ⟨diagonal_shattered, card_le_two ![0, 1, 1] (by decide), card_le_two ![0, 0, 1] (by decide),
    fun w c => pin_card_le_one (exF_pin_table w c), fun w c => pin_card_le_one (exG_pin_table w c)⟩

end DirectSumDims
