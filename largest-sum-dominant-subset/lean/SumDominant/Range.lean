import SumDominant.Geometry

namespace SumDominant

open Finset

/-- Lemma 5.2: a set `B` with few elements whose sums miss at most `u` integers below `L`. -/
private theorem from_basis {c n u L : ℕ} {B : Finset ℤ} (hc : 29 ≤ c)
    (hn : 4 * (3 * c + 3) ≤ n) (size : L + 1 = c + 2 * B.card + u)
    (few : 3 * B.card + 2 * u ≤ c + 6) (hb : B ⊆ window L) (hz : 0 ∈ B)
    (cover : L ≤ front L B B + u) :
    ∃ A : Finset ℤ, A ⊆ Icc 0 ((n : ℤ) - 1) ∧ 0 ∈ A ∧ (n : ℤ) - 1 ∈ A ∧
      n ≤ A.card + (3 * c + 3) ∧
      (image₂ (· - ·) A A).card + c ≤ (image₂ (· + ·) A A).card := by
  have h0 : (0 : ℤ) ∈ window L := hb hz
  have h₁ : front L {0} {0} = 1 := by
    have he : sums {0} {0} ∩ window L = {0} := by
      ext
      simp [mem_sums]
      have := mem_window.mp h0
      omega
    rw [front, he, card_singleton]
  have h₂ : front L {0} B = B.card := by
    have he : sums {0} B ∩ window L = B := by
      ext
      simp only [mem_sums, mem_inter, mem_singleton]
      simp
      exact fun h => mem_window.mp (hb h)
    rw [front, he]
  obtain ⟨A, ha, z, m, h, s, d⟩ := assemble (n := n) (X := {0}) (by omega)
    (singleton_subset_iff.mpr h0) hb (mem_singleton_self _) hz
  rw [h₁] at s
  rw [h₂] at d
  rw [card_singleton] at h
  unfold sums at s
  exact ⟨A, ha, z, m, by omega, by omega⟩

private def firstBasis : Finset ℤ := {0, 1, 3, 4, 9, 14, 16, 21, 22, 24, 25}
private def secondBasis : Finset ℤ := {0, 1, 3, 4, 9, 11, 16, 18, 23, 24, 26, 27}
private def thirdBasis : Finset ℤ := {0, 1, 3, 4, 9, 11, 16, 21, 23, 28, 29, 31, 32}

/-- The integers `0`, `1`, `2`, `3`, the multiples of four up to `4 * h`, and the next three. -/
private def basis (h : ℕ) : Finset ℤ :=
  Icc 1 3 ∪ (Icc 0 (h : ℤ)).image (fun j => 4 * j) ∪ Icc (4 * (h : ℤ) + 1) (4 * h + 3)

private theorem basis_mem {h : ℕ} {x : ℤ} :
    x ∈ basis h ↔ (1 ≤ x ∧ x ≤ 3 ∨ ∃ j : ℤ, (0 ≤ j ∧ j ≤ h) ∧ 4 * j = x) ∨
      4 * (h : ℤ) + 1 ≤ x ∧ x ≤ 4 * h + 3 := by
  simp only [basis, mem_union, mem_Icc, mem_image]

private theorem basis_card {h : ℕ} (pos : 0 < h) : (basis h).card = h + 7 := by
  let B := (Icc 0 (h : ℤ)).image (fun j => 4 * j)
  have d₁ : Disjoint (Icc 1 3) B := by
    refine disjoint_left.mpr fun x h₁ h₂ => ?_
    obtain ⟨j, _, rfl⟩ := mem_image.mp h₂
    rw [mem_Icc] at h₁
    omega
  have d₂ : Disjoint (Icc 1 3 ∪ B) (Icc (4 * (h : ℤ) + 1) (4 * h + 3)) := by
    refine disjoint_left.mpr fun x h₁ h₂ => ?_
    simp only [B, mem_union, mem_image, mem_Icc] at h₁ h₂
    rcases h₁ with h' | ⟨j, hj, rfl⟩ <;> omega
  have c : B.card = h + 1 := by
    rw [show B = (Icc 0 (h : ℤ)).image (fun j => 4 * j) from rfl,
      card_image_of_injective _ (by intro j k e; dsimp at e; omega), Int.card_Icc]
    omega
  rw [basis, card_union_of_disjoint d₂, card_union_of_disjoint d₁, c,
    Int.card_Icc, Int.card_Icc]
  omega

private theorem basis_cover (h : ℕ) : window (8 * h + 7) ⊆ sums (basis h) (basis h) := by
  intro z hz
  have := mem_window.mp hz
  have four (j : ℤ) (lo : 0 ≤ j) (hi : j ≤ h) : 4 * j ∈ basis h :=
    basis_mem.mpr (.inl (.inr ⟨j, ⟨lo, hi⟩, rfl⟩))
  have start (x : ℤ) (h₁ : 0 ≤ x) (h₂ : x ≤ 3) : x ∈ basis h := by
    by_cases h : x = 0
    · exact basis_mem.mpr (.inl (.inr ⟨0, by omega⟩))
    exact basis_mem.mpr (.inl (.inl (by omega)))
  have finish (x : ℤ) (h₁ : 4 * (h : ℤ) ≤ x) (h₂ : x ≤ 4 * h + 3) : x ∈ basis h := by
    by_cases h' : x = 4 * h
    · exact basis_mem.mpr (.inl (.inr ⟨h, by omega⟩))
    exact basis_mem.mpr (.inr (by omega))
  rw [mem_sums]
  by_cases h₁ : z ≤ 4 * h + 3
  · exact ⟨_, four (z / 4) (by omega) (by omega), _, start (z % 4) (by omega) (by omega),
      by omega⟩
  by_cases h₂ : z ≤ 8 * h + 3
  · exact ⟨_, four (z / 4 - h) (by omega) (by omega),
      _, finish (4 * h + z % 4) (by omega) (by omega), by omega⟩
  exact ⟨_, finish (4 * h + 3) (by omega) (by omega),
    _, finish (z - (4 * h + 3)) (by omega) (by omega), by omega⟩

private theorem window_mono {K L : ℕ} (h : K ≤ L) : window K ⊆ window L := by
  intro x hx
  have := mem_window.mp hx
  exact mem_window.mpr (by omega)

theorem rangeTheorem : RangeStatement := by
  intro c n hc hn
  by_cases h₁ : c = 29
  · have e : firstBasis.card = 11 ∧ front 51 firstBasis firstBasis = 50 := by decide +kernel
    exact from_basis (B := firstBasis) (L := 51) (u := 1) hc hn (by omega) (by omega) (by decide) (by decide)
      (by omega)
  by_cases h₂ : c ≤ 32
  · have e : secondBasis.card = 12 ∧ secondBasis ⊆ window 28 ∧
        window 55 ⊆ sums secondBasis secondBasis := by decide +kernel
    exact from_basis (B := secondBasis) (L := c + 23) (u := 0) hc hn (by omega) (by omega)
      (Subset.trans e.2.1 (window_mono (by omega))) (by decide)
      (by rw [front_full (Subset.trans (window_mono (by omega)) e.2.2)])
  by_cases h₃ : c ≤ 38
  · have e : thirdBasis.card = 13 ∧ thirdBasis ⊆ window 33 ∧
        window 65 ⊆ sums thirdBasis thirdBasis := by decide +kernel
    exact from_basis (B := thirdBasis) (L := c + 25) (u := 0) hc hn (by omega) (by omega)
      (Subset.trans e.2.1 (window_mono (by omega))) (by decide)
      (by rw [front_full (Subset.trans (window_mono (by omega)) e.2.2)])
  obtain ⟨h, hh⟩ : ∃ h : ℕ, h + 5 = c / 3 := ⟨c / 3 - 5, by omega⟩
  have e := basis_card (h := h) (by omega)
  refine from_basis (B := basis h) (L := c + 2 * h + 13) (u := 0) hc hn (by omega) (by omega) ?_
    (basis_mem.mpr (.inl (.inr ⟨0, by omega⟩)))
    (by rw [front_full (Subset.trans (window_mono (by omega)) (basis_cover h))])
  intro x hx
  rw [mem_window]
  rcases basis_mem.mp hx with (h' | ⟨j, hj, rfl⟩) | h' <;> omega

end SumDominant
