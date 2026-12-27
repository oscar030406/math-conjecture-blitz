import SumDominant.Geometry
import SumDominant.Paths
import Mathlib.Data.Finset.Max
import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Ring

namespace SumDominant

open Finset

/-- Lemma 2.1: far from the two ends an integer has at least `2 * h + 1` representations as a sum
of two elements of `[0, m]`, and the missing elements spoil at most `2 * h` of them. -/
private theorem dense {m : ℤ} {h : ℕ} {X Y : Finset ℤ}
    (hx : (Icc 0 m \ X).card ≤ h) (hy : (Icc 0 m \ Y).card ≤ h) :
    Icc ((2 * h : ℕ) : ℤ) (2 * m - ↑(2 * h : ℕ)) ⊆ sums X Y := by
  intro z hz
  rw [mem_Icc] at hz
  by_contra e
  let U := Icc (max 0 (z - m)) (min m z)
  have sub : U ⊆ (Icc 0 m \ X) ∪ mirror z (Icc 0 m \ Y) := by
    intro x hu
    have a := mem_Icc.mp hu
    rw [mem_union, mem_mirror, mem_sdiff, mem_sdiff, mem_Icc, mem_Icc]
    by_cases he : x ∈ X
    · exact .inr ⟨by omega, fun he' => e (mem_sums.mpr ⟨x, he, _, he', by omega⟩)⟩
    exact .inl ⟨by omega, he⟩
  have hc := (card_le_card sub).trans (card_union_le _ _)
  unfold U at hc
  rw [Int.card_Icc, card_mirror] at hc
  omega

private theorem hole_count {m : ℤ} {L : ℕ} (len : 2 * (L : ℤ) ≤ m + 1) (X : Finset ℤ) :
    (window L \ X).card + (window L \ mirror m X).card ≤ (Icc 0 m \ X).card := by
  let U := window L \ X
  let V := mirror m (window L \ mirror m X)
  have hi (z : ℤ) : z ∈ V ↔ (0 ≤ m - z ∧ m - z < L) ∧ z ∉ X := by
    simp [V]
  have dis : Disjoint U V := by
    refine disjoint_left.mpr fun z hu hv => ?_
    have := mem_window.mp (mem_sdiff.mp hu).1
    have := (hi _).mp hv
    omega
  have sub : U ∪ V ⊆ Icc 0 m \ X := by
    intro z h
    rw [mem_sdiff, mem_Icc]
    rcases mem_union.mp h with h | h
    · obtain ⟨h, hn⟩ := mem_sdiff.mp h
      have := mem_window.mp h
      exact ⟨by omega, hn⟩
    obtain ⟨h, hn⟩ := (hi _).mp h
    exact ⟨by omega, hn⟩
  have h := card_le_card sub
  rw [card_union_of_disjoint dis, show V = mirror m (window L \ mirror m X) from rfl,
    card_mirror] at h
  exact h

/-- The integers below `L` that are missing from the sumset. -/
private def gaps (L : ℕ) (X Y : Finset ℤ) := window L \ sums X Y

private theorem front_gaps (L : ℕ) (X Y : Finset ℤ) :
    front L X Y + (gaps L X Y).card = L := by
  rw [front, inter_comm, gaps, card_inter_add_card_sdiff, card_window]

private theorem gaps_comm (L : ℕ) (X Y : Finset ℤ) : gaps L X Y = gaps L Y X := by
  rw [gaps, sums_comm, gaps]

private theorem gaps_sub {L : ℕ} {X Y : Finset ℤ} (zx : 0 ∈ X) : gaps L X Y ⊆ window L \ Y := by
  intro z h
  obtain ⟨hw, hn⟩ := mem_sdiff.mp h
  exact mem_sdiff.mpr ⟨hw, fun hz => hn (mem_sums.mpr ⟨_, zx, _, hz, zero_add _⟩)⟩

/-- At most `j * (j + 1) / 2` integers are sums of two of `j` given integers. -/
private theorem sums_card (S : Finset ℤ) : 2 * (sums S S).card ≤ S.card * (S.card + 1) := by
  have h := pathTheorem ℤ {0} S S (sums S S) (by
    intro x hx y hy z _ _
    rwa [mem_singleton.mp hx, zero_add])
  rw [sum_singleton, card_singleton] at h
  have e : (sums S S).filter (fun t => t - 0 ∈ image₂ (· + ·) S S) = sums S S :=
    filter_true_of_mem fun t ht => by rwa [sub_zero]
  rwa [e] at h

/-- If `Y` has at most `j` elements below `h`, then at most `j * (j - 1) / 2` integers below `h` lie
outside `Y` and in `Y + Y`. -/
private theorem earlier {q : ℤ} {L h j : ℕ} {Y : Finset ℤ}
    (bound : Y ⊆ Icc 0 q) (hL : h ≤ L) (hj : (Y ∩ window h).card ≤ j) :
    2 * (window h \ Y).card ≤ 2 * (gaps L Y Y).card + j * (j - 1) := by
  set S := Y ∩ window h with hS
  have sub : window h ⊆ gaps L Y Y ∪ sums S S := by
    intro z hz
    have := mem_window.mp hz
    by_cases e : z ∈ sums Y Y
    · have ht : z ∈ sums Y Y ∩ window h := mem_inter.mpr ⟨e, hz⟩
      rw [front_cut bound bound] at ht
      exact mem_union.mpr (.inr (mem_inter.mp ht).1)
    exact mem_union.mpr (.inl (mem_sdiff.mpr ⟨mem_window.mpr (by omega), e⟩))
  have h₁ := (card_le_card sub).trans (card_union_le _ _)
  have h₂ := sums_card S
  have h₃ := card_inter_add_card_sdiff (window h) Y
  rw [inter_comm, ← hS, card_window] at h₃
  rw [card_window] at h₁
  have h₄ : S.card * (S.card + 1) ≤ 2 * S.card + j * (j - 1) := by
    have := Nat.mul_le_mul hj (show S.card - 1 ≤ j - 1 by omega)
    rcases Nat.eq_zero_or_pos S.card with e | e
    · simp [e]
    rw [show S.card + 1 = 2 + (S.card - 1) by omega, Nat.mul_add]
    omega
  omega

/-- The missing integers of `X + Y` that lie in `y + X + X`. -/
private def countFrom (L : ℕ) (X Y : Finset ℤ) (y : ℤ) :=
  ((gaps L X Y).filter fun z => z - y ∈ sums X X).card

private theorem targets {X Y : Finset ℤ} {L : ℕ} {y : ℤ} (zx : 0 ∈ X) (hy : 0 ≤ y) :
    (gaps L X Y).card ≤ (window y.toNat \ Y).card + (gaps L X X).card +
      countFrom L X Y y := by
  let D := gaps L X Y
  have sub : D ⊆ (window y.toNat \ Y) ∪ (gaps L X X).image (y + ·) ∪
      D.filter (fun z => z - y ∈ sums X X) := by
    intro z hz
    rw [mem_union, mem_union, mem_filter]
    obtain ⟨hw, hn⟩ := mem_sdiff.mp (gaps_sub zx hz)
    have := mem_window.mp hw
    by_cases h : z < y
    · exact .inl (.inl (mem_sdiff.mpr ⟨mem_window.mpr (by omega), hn⟩))
    by_cases he : z - y ∈ sums X X
    · exact .inr ⟨hz, he⟩
    exact .inl (.inr (mem_image.mpr ⟨z - y,
      mem_sdiff.mpr ⟨mem_window.mpr (by omega), he⟩, by omega⟩))
  have h := (card_le_card sub).trans (card_union_le _ _)
  have h' := card_union_le (window y.toNat \ Y) ((gaps L X X).image (y + ·))
  rw [card_image_of_injective _ (by intro x y e; exact add_left_cancel e)] at h'
  exact h.trans (Nat.add_le_add_right h' _)

/-- Add the bounds of `targets` for the least elements of `Y`. If `Y` has fewer than `m` elements
below `L`, the bound of `earlier` replaces the missing ones. -/
private theorem accumulate {q : ℤ} {L : ℕ} {X Y : Finset ℤ}
    (bound : Y ⊆ Icc 0 q) (zx : 0 ∈ X) (m : ℕ) :
    ∃ A ⊆ Y ∩ window L, A.card ≤ m ∧ 2 * m * (gaps L X Y).card ≤
      2 * m * ((gaps L X X).card + (gaps L Y Y).card) + ∑ i ∈ range m, i * (i - 1) +
        2 * ∑ y ∈ A, countFrom L X Y y := by
  induction m with
  | zero => exact ⟨∅, empty_subset _, by simp⟩
  | succ j ih =>
    obtain ⟨A, ha, ca, old⟩ := ih
    rw [sum_range_succ]
    by_cases hu : ((Y ∩ window L) \ A).Nonempty
    · let y := ((Y ∩ window L) \ A).min' hu
      obtain ⟨hy, hn⟩ := mem_sdiff.mp (show y ∈ (Y ∩ window L) \ A from min'_mem _ _)
      have wy := mem_window.mp (mem_inter.mp hy).2
      have sub : Y ∩ window y.toNat ⊆ A := by
        intro z hz
        obtain ⟨hz, hw⟩ := mem_inter.mp hz
        have := mem_window.mp hw
        by_contra hn
        have : y ≤ z := min'_le _ _ (mem_sdiff.mpr
          ⟨mem_inter.mpr ⟨hz, mem_window.mpr (by omega)⟩, hn⟩)
        omega
      refine ⟨insert y A, insert_subset hy ha, ?_, ?_⟩
      · rw [card_insert_of_notMem hn]
        omega
      rw [sum_insert hn]
      have h := earlier bound (show y.toNat ≤ L by omega) ((card_le_card sub).trans ca)
      have e := targets (Y := Y) (L := L) zx wy.1
      linarith
    have sub : Y ∩ window L ⊆ A := by
      intro y hy
      by_contra hn
      exact hu ⟨_, mem_sdiff.mpr ⟨hy, hn⟩⟩
    refine ⟨A, ha, by omega, ?_⟩
    have h := earlier bound (Nat.le_refl L) ((card_le_card sub).trans ca)
    have e := card_le_card (gaps_sub (L := L) (Y := Y) zx)
    linarith

/-- If `y` lies in `Y` and `y + a + t` is missing from `X + Y`, then `y + a` lies in `X + Y`, but
not in `Y`. -/
private theorem middle {m : ℤ} {L : ℕ} {X Y : Finset ℤ} (bx : X ⊆ Icc 0 m) :
    ∀ y ∈ Y ∩ window L, ∀ a ∈ X, ∀ t ∈ X, y + a + t ∈ gaps L X Y →
      y + a ∈ (window L \ Y) \ gaps L X Y := by
  intro y hy a ha t ht hz
  obtain ⟨hy, hw⟩ := mem_inter.mp hy
  obtain ⟨hwz, hd⟩ := mem_sdiff.mp hz
  have := mem_window.mp hw
  have := mem_window.mp hwz
  have := mem_Icc.mp (bx ha)
  have := mem_Icc.mp (bx ht)
  refine mem_sdiff.mpr ⟨mem_sdiff.mpr ⟨mem_window.mpr (by omega), ?_⟩, ?_⟩
  · exact fun h => hd (mem_sums.mpr ⟨_, ht, _, h, by omega⟩)
  exact fun h => (mem_sdiff.mp h).2 (mem_sums.mpr ⟨_, ha, _, hy, add_comm _ _⟩)

/-- The bound (6.2), multiplied by `4 * m`. -/
private theorem one_side {q : ℤ} {L r δ : ℕ} {X Y : Finset ℤ}
    (bx : X ⊆ Icc 0 q) (bound : Y ⊆ Icc 0 q) (zx : 0 ∈ X)
    (cost : 2 * (gaps L X Y).card + 2 * ((window L \ Y) \ gaps L X Y).card ≤ r)
    (loss : δ + 2 * (gaps L X Y).card = r + (gaps L X X).card + (gaps L Y Y).card) (m : ℕ) :
    4 * m * r ≤ 8 * m * δ + δ ^ 2 + 4 * ∑ i ∈ range m, i * (i - 1) := by
  obtain ⟨A, ha, ca, total⟩ := accumulate (L := L) bound zx m
  have h := pathTheorem ℤ A X ((window L \ Y) \ gaps L X Y) (gaps L X Y)
    (fun _ hh => middle bx _ (ha hh))
  change 2 * (∑ y ∈ A, countFrom L X Y y) ≤ _ at h
  generalize ((window L \ Y) \ gaps L X Y).card = p at *
  have h' := h.trans (Nat.mul_le_mul_left p (Nat.add_le_add_left ca p))
  have e₁ := congrArg (m * ·) loss
  have e₂ := Nat.mul_le_mul_left m
    (show (gaps L X X).card + (gaps L Y Y).card + 2 * p ≤ δ by omega)
  have e₃ := Nat.mul_le_mul (show 2 * p ≤ δ by omega) (show 2 * p ≤ δ by omega)
  nlinarith

private theorem anchored {r : ℕ} {m : ℤ} {X : Finset ℤ}
    (bx : X ⊆ Icc 0 m) (zx : 0 ∈ X) (mx : m ∈ X)
    (budget : (Icc 0 m \ X).card ≤ r) (len : 4 * ((Icc 0 m \ X).card : ℤ) ≤ m + 1) (k : ℕ) :
    let δ := (image₂ (· - ·) X X).card + r - (sums X X).card
    4 * k * r ≤ 8 * k * δ + δ ^ 2 + 4 * ∑ i ∈ range k, i * (i - 1) := by
  intro δ
  let Y := mirror m X
  let h := (Icc 0 m \ X).card
  let L := 2 * h
  have bound : Y ⊆ Icc 0 m := mirror_bounds bx
  have zy : 0 ∈ Y := mem_mirror.mpr (by simpa)
  have holes : (Icc 0 m \ Y).card ≤ h := by
    rw [card_sdiff_of_subset bound, show Y = mirror m X from rfl, card_mirror]
    exact le_of_eq (card_sdiff_of_subset bx).symm
  have ml := mem_Icc.mp (bx zx)
  have l : 2 * (L : ℤ) ≤ m + 1 := by dsimp only [L, h]; omega
  obtain ⟨cs, cd⟩ := counts (m := m) (L := L) (by omega) bx
    (dense (le_refl h) (le_refl h)) (dense (le_refl h) holes)
  have cost := (hole_count l X).trans budget
  have sx := front_gaps L X X
  have sy := front_gaps L Y Y
  have s := front_gaps L X Y
  have gx := card_sdiff_add_card_eq_card (gaps_sub (L := L) (X := Y) (Y := X) zy)
  have gy := card_sdiff_add_card_eq_card (gaps_sub (L := L) (X := X) (Y := Y) zx)
  rw [gaps_comm L Y X] at gx
  have loss : δ + 2 * (gaps L X Y).card = r + (gaps L X X).card + (gaps L Y Y).card := by
    unfold Y δ at *
    omega
  by_cases c : ((window L \ Y) \ gaps L X Y).card ≤ ((window L \ X) \ gaps L X Y).card
  · exact one_side bx bound zx (by unfold Y at *; omega) loss k
  · refine one_side bound bx zy (L := L) ?_ ?_ k <;> rw [gaps_comm L Y X]
    · unfold Y at *; omega
    · omega

private theorem translate (A : Finset ℤ) (p : ℤ) :
    let X := A.image (· - p)
    X.card = A.card ∧ (sums X X).card = (sums A A).card ∧
      image₂ (· - ·) X X = image₂ (· - ·) A A := by
  intro X
  have s : sums X X = (sums A A).image (· - 2 * p) := by
    ext z
    rw [mem_sums, mem_image]
    constructor
    · rintro ⟨u, hu, v, hv, rfl⟩
      obtain ⟨x, hx, rfl⟩ := mem_image.mp hu
      obtain ⟨y, hy, rfl⟩ := mem_image.mp hv
      exact ⟨_, mem_sums.mpr ⟨_, hx, _, hy, rfl⟩, by omega⟩
    · rintro ⟨t, ht, rfl⟩
      obtain ⟨x, hx, y, hy, rfl⟩ := mem_sums.mp ht
      exact ⟨_, mem_image.mpr ⟨x, hx, rfl⟩, _, mem_image.mpr ⟨y, hy, rfl⟩, by omega⟩
  refine ⟨card_image_of_injective _ (by intro x y e; dsimp at e; omega), ?_, ?_⟩
  · rw [s, card_image_of_injective _ (by intro x y e; dsimp at e; omega)]
  ext z
  rw [mem_image₂, mem_image₂]
  constructor
  · rintro ⟨u, hu, v, hv, rfl⟩
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hu
    obtain ⟨y, hy, rfl⟩ := mem_image.mp hv
    exact ⟨_, hx, _, hy, by omega⟩
  rintro ⟨x, hx, y, hy, rfl⟩
  exact ⟨_, mem_image.mpr ⟨x, hx, rfl⟩, _, mem_image.mpr ⟨y, hy, rfl⟩, by omega⟩

private theorem range_sum (k : ℕ) : 3 * ∑ i ∈ range (k + 1), i * (i - 1) ≤ (k + 1) * (k * k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, Nat.add_sub_cancel]
    nlinarith

/-- Choose `m` with `(m - 1) ^ 2 ≤ r - 2 * δ < m ^ 2`. -/
private theorem optimize {r δ : ℕ}
    (h : ∀ m, 4 * m * r ≤ 8 * m * δ + δ ^ 2 + 4 * ∑ i ∈ range m, i * (i - 1)) :
    64 * (r - 2 * δ) ^ 3 ≤ 9 * δ ^ 4 := by
  rcases Nat.le_total r (2 * δ) with le | le
  · rw [Nat.sub_eq_zero_of_le le]
    simp
  obtain ⟨q, rfl⟩ := Nat.exists_eq_add_of_le le
  rw [Nat.add_sub_cancel_left]
  have lo := Nat.sqrt_le q
  have hi := Nat.lt_succ_sqrt q
  have sum := range_sum (Nat.sqrt q)
  have h := h (Nat.sqrt q + 1)
  change q < (Nat.sqrt q + 1) * (Nat.sqrt q + 1) at hi
  have low := Nat.mul_le_mul_left (Nat.sqrt q + 1) lo
  generalize Nat.sqrt q + 1 = m at *
  have key : 8 * (m * q) ≤ 3 * δ ^ 2 := by nlinarith
  calc
    64 * q ^ 3 = 64 * q ^ 2 * q := by ring
    _ ≤ 64 * q ^ 2 * (m * m) := Nat.mul_le_mul_left _ hi.le
    _ = (8 * (m * q)) ^ 2 := by ring
    _ ≤ (3 * δ ^ 2) ^ 2 := Nat.pow_le_pow_left key 2
    _ = 9 * δ ^ 4 := by ring

theorem lossTheorem : LossStatement := by
  intro r n hr hn A ha hc
  have ne : A.Nonempty := card_pos.mp (by omega)
  let p := A.min' ne
  let q := A.max' ne
  let X := A.image (· - p)
  have hp : p ∈ A := min'_mem _ _
  have hq : q ∈ A := max'_mem _ _
  have bx : X ⊆ Icc 0 (q - p) := by
    intro t ht
    obtain ⟨x, hx, rfl⟩ := mem_image.mp ht
    have : p ≤ x := min'_le A x hx
    have : x ≤ q := le_max' A x hx
    exact mem_Icc.mpr (by omega)
  have zx : 0 ∈ X := mem_image.mpr ⟨_, hp, by omega⟩
  have mx : q - p ∈ X := mem_image.mpr ⟨_, hq, rfl⟩
  obtain ⟨ex, es, ed⟩ := translate A p
  have eq : (Icc 0 (q - p) \ X).card = (q - p + 1).toNat - A.card := by
    rw [card_sdiff_of_subset bx, Int.card_Icc, sub_zero]
    change (q - p + 1).toNat - (A.image (· - p)).card = _
    rw [ex]
  have := mem_Icc.mp (ha hp)
  have := mem_Icc.mp (ha hq)
  have hpq : p ≤ q := min'_le A q hq
  have h := anchored (r := r) bx zx mx (by omega) (by omega)
  unfold X at h
  rw [es, ed] at h
  exact optimize h

end SumDominant
