import SumDominant.Geometry
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SumDominant

open Finset

/-- The integers `e + a * k` with `0 ≤ e < s` and `0 ≤ k < m`. -/
private def blocks (a s m : ℕ) : Finset ℤ :=
  image₂ (fun e k => e + (a : ℤ) * k) (window s) (window m)

private theorem blocks_card (a s m : ℕ) : (blocks a s m).card ≤ s * m := by
  simpa [blocks] using card_image₂_le (fun e k => e + (a : ℤ) * k) (window s) (window m)

private theorem mem_blocks {a s m : ℕ} {e k z : ℤ} (he : 0 ≤ e) (hs : e < s) (sa : s ≤ a)
    (hz : 0 ≤ z) (lt : z < a * m) (eq : e + a * k = z) : z ∈ blocks a s m := by
  have sa : (s : ℤ) ≤ a := by exact_mod_cast sa
  have lo : 0 ≤ k := by
    by_contra! h
    nlinarith
  have hi : k < m := by
    by_contra! h
    nlinarith
  exact mem_image₂.mpr ⟨e, mem_window.mpr ⟨he, hs⟩, k, mem_window.mpr ⟨lo, hi⟩, eq⟩

private theorem emod_le {t m : ℤ} (ht : 0 ≤ t) (hm : 0 < m) : t % m ≤ t := by
  linarith [Int.emod_add_mul_ediv t m, Int.mul_nonneg hm.le (Int.ediv_nonneg ht hm.le)]

/-- The integers below `L` whose digits 2 and 3 or whose digits 0 and 1 in base `b` are zero. -/
private def left (b L : ℕ) : Finset ℤ :=
  (window L).filter fun t => t < (b : ℤ) ^ 2 ∨ (b : ℤ) ^ 2 ∣ t

/-- The integers below `L` whose digits 1 and 2 or whose digits 0 and 3 in base `b` are zero. -/
private def right (b L : ℕ) : Finset ℤ :=
  (window L).filter fun t => t % (b : ℤ) ^ 3 < b ∨ t < (b : ℤ) ^ 3 ∧ (b : ℤ) ∣ t

private theorem left_cover {b L : ℕ} (hb : 0 < b) : window L ⊆ sums (left b L) (left b L) := by
  intro t ht
  have := mem_window.mp ht
  have pos : 0 < (b : ℤ) ^ 2 := by positivity
  have lo := Int.emod_nonneg t pos.ne'
  have lt := Int.emod_lt_of_pos t pos
  have le := emod_le this.1 pos
  have eq := Int.emod_add_mul_ediv t ((b : ℤ) ^ 2)
  refine mem_sums.mpr ⟨t % (b : ℤ) ^ 2, ?_, t - t % (b : ℤ) ^ 2, ?_, by omega⟩
  · exact mem_filter.mpr ⟨mem_window.mpr (by omega), .inl lt⟩
  · exact mem_filter.mpr ⟨mem_window.mpr (by omega), .inr ⟨t / (b : ℤ) ^ 2, by omega⟩⟩

private theorem right_cover {b L : ℕ} (hb : 0 < b) :
    window L ⊆ sums (right b L) (right b L) := by
  intro t ht
  have := mem_window.mp ht
  have pos : 0 < (b : ℤ) := by exact_mod_cast hb
  have big : (b : ℤ) ≤ (b : ℤ) ^ 3 := le_self_pow₀ (by omega) (by decide)
  set u := t % (b : ℤ) ^ 3 with hu
  have u₀ : 0 ≤ u := Int.emod_nonneg t (by positivity)
  have u₁ : u < (b : ℤ) ^ 3 := Int.emod_lt_of_pos t (by positivity)
  have u₂ : u ≤ t := emod_le this.1 (by positivity)
  have e₀ := Int.emod_nonneg u pos.ne'
  have e₁ := Int.emod_lt_of_pos u pos
  have e₂ := emod_le u₀ pos
  have eq := Int.emod_add_mul_ediv u b
  have eq' := Int.emod_add_mul_ediv t ((b : ℤ) ^ 3)
  refine mem_sums.mpr ⟨t - u + u % b, ?_, u - u % b, ?_, by omega⟩
  · refine mem_filter.mpr ⟨mem_window.mpr (by omega), .inl ?_⟩
    rw [show t - u + u % b = u % b + (b : ℤ) ^ 3 * (t / (b : ℤ) ^ 3) by omega,
      Int.add_mul_emod_self_left, Int.emod_eq_of_lt e₀ (by omega)]
    exact e₁
  · exact mem_filter.mpr ⟨mem_window.mpr (by omega), .inr ⟨by omega, u / b, by omega⟩⟩

/-- A sum below `b ^ 4` of an element of `left` and an element of `right` has a digit zero. -/
private theorem mixed_digits {b L : ℕ} (hb : 0 < b) (hL : L ≤ b ^ 4) :
    sums (left b L) (right b L) ∩ window L ⊆
      (window (b ^ 3) ∪ blocks b 1 (b ^ 3)) ∪
        (blocks (b ^ 2) b (b ^ 2) ∪ blocks (b ^ 3) (b ^ 2) b) := by
  intro z hz
  obtain ⟨hz, hw⟩ := mem_inter.mp hz
  obtain ⟨x, hx, y, hy, rfl⟩ := mem_sums.mp hz
  obtain ⟨wx, hx⟩ := mem_filter.mp hx
  obtain ⟨wy, hy⟩ := mem_filter.mp hy
  have hw := mem_window.mp hw
  have wx := mem_window.mp wx
  have wy := mem_window.mp wy
  have hL : (L : ℤ) ≤ (b : ℤ) ^ 4 := by exact_mod_cast hL
  have pos : 0 < (b : ℤ) := by exact_mod_cast hb
  have le₂ : b ≤ b ^ 2 := le_self_pow₀ (by omega) (by decide)
  have le₃ : b ^ 2 ≤ b ^ 3 := Nat.pow_le_pow_right hb (by decide)
  simp only [mem_union]
  have y₀ := Int.emod_nonneg y (b := (b : ℤ) ^ 3) (by positivity)
  have eq := Int.emod_add_mul_ediv y ((b : ℤ) ^ 3)
  rcases hx with hx | ⟨k, rfl⟩ <;> rcases hy with hy | ⟨hy, m, rfl⟩
  · by_cases h : x + y % (b : ℤ) ^ 3 < (b : ℤ) ^ 2
    · refine .inr (.inr (mem_blocks (e := x + y % (b : ℤ) ^ 3) (k := y / (b : ℤ) ^ 3)
        (by omega) (by push_cast; omega) le₃ hw.1 ?_ (by push_cast; omega)))
      push_cast
      linarith [show (b : ℤ) ^ 3 * b = (b : ℤ) ^ 4 by ring]
    · refine .inr (.inl (mem_blocks (e := x + y % (b : ℤ) ^ 3 - (b : ℤ) ^ 2)
        (k := 1 + b * (y / (b : ℤ) ^ 3)) (by omega) (by omega) le₂ hw.1 ?_ ?_))
      · push_cast
        linarith [show (b : ℤ) ^ 2 * (b : ℤ) ^ 2 = (b : ℤ) ^ 4 by ring]
      · push_cast
        linear_combination eq
  · by_cases h : x + b * m < (b : ℤ) ^ 3
    · exact .inl (.inl (mem_window.mpr ⟨hw.1, by push_cast; exact h⟩))
    · refine .inr (.inr (mem_blocks (e := x + b * m - (b : ℤ) ^ 3) (k := 1)
        (by omega) (by push_cast; omega) le₃ hw.1 ?_ (by push_cast; omega)))
      push_cast
      linarith [show (b : ℤ) ^ 3 * b = (b : ℤ) ^ 4 by ring]
  · refine .inr (.inl (mem_blocks (e := y % (b : ℤ) ^ 3) (k := k + b * (y / (b : ℤ) ^ 3))
      y₀ hy le₂ hw.1 ?_ ?_))
    · push_cast
      linarith [show (b : ℤ) ^ 2 * (b : ℤ) ^ 2 = (b : ℤ) ^ 4 by ring]
    · push_cast
      linear_combination eq
  · refine .inl (.inr (mem_blocks (e := 0) (k := b * k + m) le_rfl (by decide) hb hw.1 ?_ ?_))
    · push_cast
      linarith [show (b : ℤ) * (b : ℤ) ^ 3 = (b : ℤ) ^ 4 by ring]
    · ring

private theorem mixed_card {b L : ℕ} (hb : 0 < b) (hL : L ≤ b ^ 4) :
    front L (left b L) (right b L) + 1 ≤ 4 * b ^ 3 := by
  have h := card_le_card (mixed_digits hb hL)
  have h₁ := card_union_le (window (b ^ 3) ∪ blocks b 1 (b ^ 3))
    (blocks (b ^ 2) b (b ^ 2) ∪ blocks (b ^ 3) (b ^ 2) b)
  have h₂ := card_union_le (blocks (b ^ 2) b (b ^ 2)) (blocks (b ^ 3) (b ^ 2) b)
  have h₃ := card_union_add_card_inter (window (b ^ 3)) (blocks b 1 (b ^ 3))
  have zero : (0 : ℤ) ∈ window (b ^ 3) ∩ blocks b 1 (b ^ 3) := by
    have w : (0 : ℤ) ∈ window (b ^ 3) := mem_window.mpr ⟨le_rfl, by positivity⟩
    exact mem_inter.mpr ⟨w, mem_image₂.mpr ⟨0, mem_window.mpr (by decide), 0, w, by simp⟩⟩
  have h₄ := card_pos.mpr ⟨_, zero⟩
  have c₀ := blocks_card b 1 (b ^ 3)
  have c₁ := blocks_card (b ^ 2) b (b ^ 2)
  have c₂ := blocks_card (b ^ 3) (b ^ 2) b
  rw [show b * b ^ 2 = b ^ 3 by ring] at c₁
  rw [show b ^ 2 * b = b ^ 3 by ring] at c₂
  rw [card_window] at h₃
  unfold front
  omega

theorem constructionTheorem : ConstructionStatement := by
  intro r b n hr size hn
  have hb : 0 < b := by
    by_contra! h
    rw [show b = 0 by omega] at size
    simp at size
    omega
  have pos : 0 < b ^ 4 := Nat.pow_pos hb
  let L := max (r / 2) 1
  have hL : L ≤ b ^ 4 := max_le (by omega) pos
  have l₁ : r / 2 ≤ L := le_max_left _ _
  have l₂ : 1 ≤ L := le_max_right _ _
  have l₃ : L ≤ r / 2 ∨ L ≤ 1 := le_max_iff.mp le_rfl
  have zero : (0 : ℤ) ∈ window L := mem_window.mpr (by omega)
  have zx : (0 : ℤ) ∈ left b L := mem_filter.mpr ⟨zero, .inr (dvd_zero _)⟩
  have zy : (0 : ℤ) ∈ right b L :=
    mem_filter.mpr ⟨zero, .inr ⟨by positivity, dvd_zero _⟩⟩
  have sx : left b L ⊆ window L := filter_subset _ _
  have sy : right b L ⊆ window L := filter_subset _ _
  obtain ⟨A, hA, zA, mA, c, s, d⟩ := assemble (n := n) (by omega) sx sy zx zy
  rw [front_full (left_cover hb), front_full (right_cover hb)] at s
  have cx := card_pos.mpr ⟨_, zx⟩
  have cy := card_pos.mpr ⟨_, zy⟩
  have h := mixed_card hb hL
  refine ⟨A, hA, zA, mA, by omega, ?_⟩
  unfold sums at s
  omega

end SumDominant
