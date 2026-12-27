import SumDominant.Statements

namespace SumDominant

open Finset

def window (L : ℕ) : Finset ℤ := Ico 0 (L : ℤ)

@[simp] theorem mem_window {L : ℕ} {x : ℤ} :
    x ∈ window L ↔ 0 ≤ x ∧ x < L := mem_Ico

@[simp] theorem card_window (L : ℕ) : (window L).card = L := by
  simp [window, Int.card_Ico]

def mirror (m : ℤ) (A : Finset ℤ) := A.image (fun x => m - x)

@[simp] theorem mem_mirror {m x : ℤ} {A : Finset ℤ} :
    x ∈ mirror m A ↔ m - x ∈ A := by
  rw [mirror, mem_image]
  exact ⟨by rintro ⟨a, ha, rfl⟩; rwa [sub_sub_cancel],
         fun h => ⟨_, h, sub_sub_cancel _ _⟩⟩

@[simp] theorem mirror_mirror (m : ℤ) (A : Finset ℤ) :
    mirror m (mirror m A) = A := by
  ext
  simp

@[simp] theorem card_mirror (m : ℤ) (A : Finset ℤ) : (mirror m A).card = A.card :=
  card_image_of_injective _ (by intro x y e; dsimp at e; omega)

theorem mirror_bounds {m : ℤ} {A : Finset ℤ} (h : A ⊆ Icc 0 m) :
    mirror m A ⊆ Icc 0 m := by
  intro x hx
  have := mem_Icc.mp (h (mem_mirror.mp hx))
  exact mem_Icc.mpr (by omega)

def sums (A B : Finset ℤ) := image₂ (· + ·) A B

theorem mem_sums {z : ℤ} {A B : Finset ℤ} :
    z ∈ sums A B ↔ ∃ x ∈ A, ∃ y ∈ B, x + y = z := mem_image₂

def front (L : ℕ) (A B : Finset ℤ) := (sums A B ∩ window L).card

theorem front_full {L : ℕ} {A B : Finset ℤ} (h : window L ⊆ sums A B) : front L A B = L := by
  rw [front, inter_eq_right.mpr h, card_window]

theorem sums_comm (A B : Finset ℤ) : sums A B = sums B A := by
  ext
  simp only [mem_sums]
  constructor <;> rintro ⟨u, hu, v, hv, rfl⟩ <;> exact ⟨v, hv, u, hu, add_comm _ _⟩

private theorem mirror_sums (m : ℤ) (A B : Finset ℤ) :
    mirror (2*m) (sums A B) = sums (mirror m A) (mirror m B) := by
  ext z
  simp only [mem_mirror, mem_sums]
  constructor <;> rintro ⟨u, hu, v, hv, he⟩
  · exact ⟨m-u, by simpa, m-v, by simpa, by omega⟩
  · exact ⟨_, hu, _, hv, by omega⟩

private theorem diff_card (m : ℤ) (A : Finset ℤ) :
    (image₂ (· - ·) A A).card = (sums A (mirror m A)).card := by
  have h : sums A (mirror m A) = (image₂ (· - ·) A A).image (fun z => m + z) := by
    ext z
    rw [mem_sums, mem_image]
    constructor
    · rintro ⟨u, hu, v, hv, rfl⟩
      exact ⟨_, mem_image₂.mpr ⟨u, hu, _, mem_mirror.mp hv, rfl⟩, by omega⟩
    · rintro ⟨t, ht, rfl⟩
      obtain ⟨u, hu, v, hv, rfl⟩ := mem_image₂.mp ht
      exact ⟨u, hu, m - v, by simpa, by omega⟩
  rw [h, card_image_of_injective _ (by intro x y e; exact add_left_cancel e)]

/-- Only the two windows remain to count once the middle is full. -/
theorem split_count {m : ℤ} {L : ℕ} {A : Finset ℤ} (len : 2 * (L : ℤ) ≤ m)
    (bound : A ⊆ Icc 0 m) (full : Icc (L : ℤ) (m-L) ⊆ A) :
    A.card + 2*L = (m+1).toNat + (A ∩ window L).card +
      (mirror m A ∩ window L).card := by
  let lo := A ∩ window L
  let mid := Icc (L : ℤ) (m-L)
  let hi := mirror m (mirror m A ∩ window L)
  have hhi (z : ℤ) : z ∈ hi ↔ z ∈ A ∧ 0 ≤ m-z ∧ m-z < L := by
    simp [hi]
  have eq : A = lo ∪ mid ∪ hi := by
    ext z
    simp only [lo, mid, mem_union, mem_Icc, mem_inter, mem_window, hhi]
    constructor
    · intro hz
      have := mem_Icc.mp (bound hz)
      by_cases h : z < L
      · exact .inl (.inl ⟨hz, by omega⟩)
      by_cases k : z ≤ m-L
      · exact .inl (.inr (by omega))
      exact .inr ⟨hz, by omega⟩
    · rintro ((hz | hz) | hz)
      · exact hz.1
      · exact full (mem_Icc.mpr hz)
      · exact hz.1
  have d₁ : Disjoint lo mid := by
    refine disjoint_left.mpr fun x a b => ?_
    have := mem_window.mp (mem_inter.mp a).2
    have := mem_Icc.mp b
    omega
  have d₂ : Disjoint (lo ∪ mid) hi := by
    refine disjoint_left.mpr fun x a b => ?_
    have := (hhi x).mp b
    simp only [lo, mid, mem_union, mem_inter, mem_window, mem_Icc] at a
    rcases a with h | h <;> omega
  have c : A.card = (A ∩ window L).card + (m-L+1-L).toNat +
      (mirror m A ∩ window L).card := by
    calc
      _ = (lo ∪ mid ∪ hi).card := congrArg card eq
      _ = _ := by
        rw [card_union_of_disjoint d₂, card_union_of_disjoint d₁]
        dsimp only [lo, mid, hi]
        rw [Int.card_Icc, card_mirror]
  omega

theorem front_cut {m : ℤ} {L : ℕ} {A B : Finset ℤ}
    (ha : A ⊆ Icc 0 m) (hb : B ⊆ Icc 0 m) :
    sums A B ∩ window L = sums (A ∩ window L) (B ∩ window L) ∩ window L := by
  ext z
  simp only [mem_inter, mem_sums]
  constructor
  · rintro ⟨⟨a, h, b, k, rfl⟩, hz⟩
    have := mem_Icc.mp (ha h)
    have := mem_Icc.mp (hb k)
    have := mem_window.mp hz
    exact ⟨⟨a, ⟨h, mem_window.mpr (by omega)⟩, b, ⟨k, mem_window.mpr (by omega)⟩, rfl⟩, hz⟩
  · rintro ⟨⟨a, h, b, k, rfl⟩, hz⟩
    exact ⟨⟨a, h.1, b, k.1, rfl⟩, hz⟩

private theorem sum_count {m : ℤ} {L : ℕ} {A B : Finset ℤ}
    (len : (L : ℤ) ≤ m) (ha : A ⊆ Icc 0 m) (hb : B ⊆ Icc 0 m)
    (full : Icc (L : ℤ) (2*m-L) ⊆ sums A B) :
    (sums A B).card + 2*L = (2*m+1).toNat + front L A B +
      front L (mirror m A) (mirror m B) := by
  have sub : sums A B ⊆ Icc 0 (2*m) := by
    intro z hz
    obtain ⟨a, h, b, k, rfl⟩ := mem_sums.mp hz
    have := mem_Icc.mp (ha h)
    have := mem_Icc.mp (hb k)
    exact mem_Icc.mpr (by omega)
  have e := split_count (by omega) sub full
  rw [mirror_sums] at e
  exact e

theorem counts {m : ℤ} {L : ℕ} {A : Finset ℤ} (len : (L : ℤ) ≤ m)
    (ha : A ⊆ Icc 0 m) (full : Icc (L : ℤ) (2*m-L) ⊆ sums A A)
    (cross : Icc (L : ℤ) (2*m-L) ⊆ sums A (mirror m A)) :
    (sums A A).card + 2*L = (2*m+1).toNat + front L A A +
      front L (mirror m A) (mirror m A) ∧
    (image₂ (· - ·) A A).card + 2*L = (2*m+1).toNat + 2 * front L A (mirror m A) := by
  refine ⟨sum_count len ha ha full, ?_⟩
  have e := sum_count len ha (mirror_bounds ha) cross
  rw [mirror_mirror] at e
  unfold front at *
  rw [sums_comm (mirror m A) A] at e
  rw [diff_card m]
  omega
/-- Both ends and a long middle interval suffice to fill the middle of a sumset. -/
private theorem fill {m : ℤ} {L : ℕ} {A B : Finset ℤ} (len : 3 * (L : ℤ) ≤ m)
    (zA : 0 ∈ A) (mA : m ∈ A) (a : Icc (L : ℤ) (m-L) ⊆ A)
    (b : Icc (L : ℤ) (m-L) ⊆ B) : Icc (L : ℤ) (2*m-L) ⊆ sums A B := by
  intro t ht
  rw [mem_Icc] at ht
  rw [mem_sums]
  by_cases h : t ≤ m-L
  · exact ⟨0, zA, t, b (mem_Icc.mpr (by omega)), by omega⟩
  by_cases k : t ≤ m
  · exact ⟨L, a (mem_Icc.mpr (by omega)), t-L, b (mem_Icc.mpr (by omega)), by omega⟩
  by_cases l : t ≤ m+L
  · exact ⟨m-L, a (mem_Icc.mpr (by omega)), t-(m-L), b (mem_Icc.mpr (by omega)), by omega⟩
  exact ⟨m, mA, t-m, b (mem_Icc.mpr (by omega)), by omega⟩

/-- Prescribe both fringes and fill every position between them. -/
theorem assemble {n L : ℕ} {X Y : Finset ℤ} (len : 4*L ≤ n)
    (bx : X ⊆ window L) (by' : Y ⊆ window L) (zx : 0 ∈ X) (zy : 0 ∈ Y) :
    ∃ A : Finset ℤ, A ⊆ Icc 0 ((n : ℤ) - 1) ∧ 0 ∈ A ∧ (n : ℤ) - 1 ∈ A ∧
      n + X.card + Y.card = A.card + 2*L ∧
      (sums A A).card + 2*L + 1 = 2*n + front L X X + front L Y Y ∧
      (image₂ (· - ·) A A).card + 2*L + 1 = 2*n + 2 * front L X Y := by
  let m := (n : ℤ) - 1
  let A := X ∪ Icc (L : ℤ) (m-L) ∪ mirror m Y
  have hp := mem_window.mp (bx zx)
  have le : 3 * (L : ℤ) ≤ m := by dsimp [m]; omega
  have h (t : ℤ) : t ∈ A ↔ t ∈ X ∨ (L : ℤ) ≤ t ∧ t ≤ m-L ∨ m-t ∈ Y := by
    simp only [A, mem_union, mem_Icc, mem_mirror, or_assoc]
  have sub : A ⊆ Icc 0 m := by
    intro t ht
    rw [mem_Icc]
    rcases (h t).mp ht with hx | ht | hy
    · have := mem_window.mp (bx hx)
      omega
    · omega
    · have := mem_window.mp (by' hy)
      omega
  have za : 0 ∈ A := (h _).mpr (.inl zx)
  have ma : m ∈ A := (h _).mpr (.inr (.inr (by simpa using zy)))
  have mid : Icc (L : ℤ) (m-L) ⊆ A := fun t ht => (h _).mpr (.inr (.inl (mem_Icc.mp ht)))
  have mid' : Icc (L : ℤ) (m-L) ⊆ mirror m A := by
    intro t ht
    rw [mem_Icc] at ht
    exact mem_mirror.mpr (mid (mem_Icc.mpr (by omega)))
  have ax : A ∩ window L = X := by
    ext t
    rw [mem_inter, h]
    constructor
    · rintro ⟨hx | ht | hy, hw⟩
      · exact hx
      · have := mem_window.mp hw
        omega
      · have := mem_window.mp hw
        have := mem_window.mp (by' hy)
        omega
    · exact fun hx => ⟨.inl hx, bx hx⟩
  have ay : mirror m A ∩ window L = Y := by
    ext t
    rw [mem_inter, mem_mirror, h, sub_sub_cancel]
    constructor
    · rintro ⟨hx | ht | hy, hw⟩
      · have := mem_window.mp hw
        have := mem_window.mp (bx hx)
        omega
      · have := mem_window.mp hw
        omega
      · exact hy
    · exact fun hy => ⟨.inr (.inr hy), by' hy⟩
  have size := split_count (by omega) sub mid
  rw [ax, ay] at size
  obtain ⟨cs, cd⟩ := counts (by omega) sub (fill le za ma mid mid) (fill le za ma mid mid')
  unfold front at cs cd
  rw [front_cut sub sub, front_cut (mirror_bounds sub) (mirror_bounds sub), ax, ay] at cs
  rw [front_cut sub (mirror_bounds sub), ax, ay] at cd
  refine ⟨A, sub, za, ma, ?_⟩
  unfold front
  dsimp only [m] at size cs cd
  omega

end SumDominant
