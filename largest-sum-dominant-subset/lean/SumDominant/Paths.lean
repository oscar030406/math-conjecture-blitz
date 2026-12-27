import Mathlib.Algebra.Group.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import SumDominant.Statements

namespace SumDominant

open Finset

variable {G : Type} [AddCommGroup G] [DecidableEq G]

private def reach (U B T : Finset G) := image₂ (· + ·) U B ∩ T

/-- Choose a nonempty subset whose neighbourhood in `M` is smallest relative to its size. -/
private theorem minimize (X M A : Finset G) (ha : A.Nonempty) :
    ∃ U ⊆ A, U.Nonempty ∧
      (reach U X M).card * A.card ≤ (reach A X M).card * U.card ∧
      ∀ V ⊆ U, (reach U X M).card * V.card ≤ (reach V X M).card * U.card := by
  by_cases h : ∀ V ⊆ A, (reach A X M).card * V.card ≤ (reach V X M).card * A.card
  · exact ⟨A, Subset.refl _, ha, le_rfl, h⟩
  simp only [not_forall, not_le] at h
  obtain ⟨V, hv, e⟩ := h
  have pos : 0 < V.card := by
    by_contra! hp
    rw [show V.card = 0 by omega, Nat.mul_zero] at e
    omega
  have lt : V.card < A.card := by
    by_contra! hh
    have := eq_of_subset_of_card_le hv hh
    subst V
    omega
  obtain ⟨U, sub, hu, f, g⟩ := minimize X M V (card_pos.mp pos)
  refine ⟨U, Subset.trans sub hv, hu, ?_, g⟩
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    _ = (reach U X M).card * V.card * A.card := by ac_rfl
    _ ≤ (reach V X M).card * U.card * A.card := Nat.mul_le_mul_right _ f
    _ = (reach V X M).card * A.card * U.card := by ac_rfl
    _ ≤ (reach A X M).card * V.card * U.card := Nat.mul_le_mul_right _ e.le
    _ = _ := by ac_rfl
termination_by A.card

private def ends (B T : Finset G) (x : G) := T.filter fun t => t - x ∈ image₂ (· + ·) B B

/-- A nonempty part `R` of `M` from which few elements of `T` can be reached. -/
private theorem batch {A B M T : Finset G} (ha : A.Nonempty)
    (live : ∀ x ∈ A, (ends B T x).Nonempty)
    (step : ∀ x ∈ A, ∀ y ∈ B, ∀ z ∈ B, x + y + z ∈ T → x + y ∈ M) :
    ∃ R ⊆ M, R.Nonempty ∧ R.card ≤ A.card ∧
      A.card * (reach R B T).card ≤ M.card * R.card := by
  obtain ⟨U, ua, hu, rate, minimal⟩ := minimize B M A ha
  obtain ⟨x, hx⟩ := hu
  obtain ⟨t, ht⟩ := live x (ua hx)
  obtain ⟨tt, hs⟩ := mem_filter.mp ht
  obtain ⟨b, hb, y, hy, e⟩ := mem_image₂.mp hs
  have e' : x + b + y = t := by rw [add_assoc, e, add_sub_cancel]
  have hit : x + b ∈ M := step x (ua hx) b hb y hy (by rwa [e'])
  let N := reach U B M
  let R := reach U {b} M
  let V := reach R B T
  let E := U.filter fun x => x + b ∈ M
  have eu : E ⊆ U := filter_subset _ _
  have er : E.image (· + b) = R := by
    ext t
    simp only [E, R, reach, mem_image, mem_filter, mem_inter, mem_image₂, mem_singleton]
    constructor
    · rintro ⟨x, ⟨hx, hm⟩, rfl⟩
      exact ⟨⟨_, hx, _, rfl, rfl⟩, hm⟩
    rintro ⟨⟨x, hx, _, rfl, rfl⟩, hm⟩
    exact ⟨_, ⟨hx, hm⟩, rfl⟩
  have eq : R.card = E.card := by
    rw [← er, card_image_of_injective _ (by intro x y e; exact add_right_cancel e)]
  have rn : R ⊆ N := inter_subset_inter
    (image₂_subset (Subset.refl _) (singleton_subset_iff.mpr hb)) (Subset.refl _)
  have small : V.card * U.card ≤ N.card * R.card := by
    have sm : V.image (· - b) ⊆ N \ reach (U \ E) B M := by
      intro t ht
      obtain ⟨t, hvt, rfl⟩ := mem_image.mp ht
      obtain ⟨hi, endt⟩ := mem_inter.mp hvt
      obtain ⟨r, hr, y, hy, rfl⟩ := mem_image₂.mp hi
      rw [← er] at hr
      obtain ⟨x, hx, rfl⟩ := mem_image.mp hr
      have mx := step x (ua (eu hx)) y hy b hb (by rwa [add_right_comm])
      rw [add_right_comm, add_sub_cancel_right]
      refine mem_sdiff.mpr ⟨mem_inter.mpr ⟨mem_image₂.mpr ⟨_, eu hx, _, hy, rfl⟩, mx⟩, ?_⟩
      intro he
      obtain ⟨u, h, z, hz, hsum⟩ := mem_image₂.mp (mem_inter.mp he).1
      obtain ⟨h, hne⟩ := mem_sdiff.mp h
      apply hne
      apply mem_filter.mpr
      refine ⟨h, step u (ua h) b hb z hz ?_⟩
      rw [add_right_comm, hsum, add_right_comm]
      exact endt
    have hs := card_le_card sm
    have inn : reach (U \ E) B M ⊆ N :=
      inter_subset_inter (image₂_subset sdiff_subset (Subset.refl _)) (Subset.refl _)
    rw [card_image_of_injective _ (by intro x y e; exact sub_left_inj.mp e),
      card_sdiff_of_subset inn] at hs
    have key := minimal (U \ E) sdiff_subset
    have he := card_le_card eu
    have hi := card_le_card inn
    have plus : V.card + (reach (U \ E) B M).card ≤ N.card := by omega
    have sum := Nat.mul_le_mul_right U.card plus
    have split : (U \ E).card + E.card = U.card := by
      rw [card_sdiff_of_subset eu, Nat.sub_add_cancel he]
    rw [Nat.add_mul] at sum
    change N.card * _ ≤ _ at key
    have total := congrArg (fun a => N.card * a) split
    rw [Nat.mul_add] at total
    rw [eq]
    omega
  have nm : N ⊆ M := inter_subset_right
  refine ⟨R, Subset.trans rn nm, ⟨x + b, ?_⟩, ?_, ?_⟩
  · exact mem_inter.mpr ⟨mem_image₂.mpr ⟨_, hx, _, mem_singleton_self _, rfl⟩, hit⟩
  · rw [eq]
    exact card_le_card (Subset.trans eu ua)
  apply Nat.le_of_mul_le_mul_right _ (card_pos.mpr (show U.Nonempty from ⟨x, hx⟩))
  have bound : N.card * A.card ≤ M.card * U.card :=
    rate.trans (Nat.mul_le_mul_right _ (card_le_card inter_subset_right))
  calc
    _ = V.card * U.card * A.card := by ac_rfl
    _ ≤ N.card * R.card * A.card := Nat.mul_le_mul_right _ small
    _ = N.card * A.card * R.card := by ac_rfl
    _ ≤ M.card * U.card * R.card := Nat.mul_le_mul_right _ bound
    _ = _ := by ac_rfl

private theorem paths_le (A B M T : Finset G)
    (step : ∀ x ∈ A, ∀ y ∈ B, ∀ z ∈ B, x + y + z ∈ T → x + y ∈ M) :
    2 * (∑ x ∈ A, (ends B T x).card) ≤ M.card * (M.card + A.card) := by
  let H := A.filter fun x => (ends B T x).Nonempty
  have ha : H ⊆ A := filter_subset _ _
  have total : ∑ x ∈ H, (ends B T x).card = ∑ x ∈ A, (ends B T x).card := by
    apply sum_subset ha
    intro x hx hn
    exact card_eq_zero.mpr (not_nonempty_iff_eq_empty.mp fun h => hn (mem_filter.mpr ⟨hx, h⟩))
  by_cases active : H.Nonempty
  case neg =>
    rw [← total, not_nonempty_iff_eq_empty.mp active, sum_empty, Nat.mul_zero]
    exact Nat.zero_le _
  obtain ⟨R, rm, hr, small, expn⟩ := batch (B := B) (T := T) active
    (fun _ h => (mem_filter.mp h).2) (fun _ h => step _ (ha h))
  let V := reach R B T
  have ok : ∀ x ∈ A, ∀ y ∈ B, ∀ z ∈ B, x + y + z ∈ T \ V → x + y ∈ M \ R := by
    intro x hx y hy z hz ht
    obtain ⟨ht, hn⟩ := mem_sdiff.mp ht
    exact mem_sdiff.mpr ⟨step _ hx _ hy _ hz ht, fun h =>
      hn (mem_inter.mpr ⟨mem_image₂.mpr ⟨_, h, _, hz, rfl⟩, ht⟩)⟩
  have balance : (M \ R).card + R.card = M.card := by
    rw [card_sdiff_of_subset rm, Nat.sub_add_cancel (card_le_card rm)]
  have ih := paths_le A B (M \ R) (T \ V) ok
  have loss : (∑ x ∈ A, (ends B T x).card) ≤
      (∑ x ∈ A, (ends B (T \ V) x).card) + M.card * R.card := by
    rw [← total]
    calc
      _ ≤ ∑ x ∈ H, ((ends B (T \ V) x).card + V.card) := by
        apply sum_le_sum
        intro x _
        apply le_trans _ (card_union_le _ _)
        apply card_le_card
        intro t ht
        obtain ⟨ht, he⟩ := mem_filter.mp ht
        by_cases h : t ∈ V
        · exact mem_union.mpr (.inr h)
        exact mem_union.mpr (.inl (mem_filter.mpr ⟨mem_sdiff.mpr ⟨ht, h⟩, he⟩))
      _ ≤ _ := by
        rw [sum_add_distrib, sum_const_nat (fun _ _ => rfl)]
        exact Nat.add_le_add (sum_le_sum_of_subset_of_nonneg ha (fun _ _ _ => Nat.zero_le _)) expn
  rw [← balance] at loss ⊢
  have le := Nat.mul_le_mul_left R.card (small.trans (card_le_card ha))
  nlinarith
termination_by M.card
decreasing_by
  have := card_pos.mpr hr
  omega

theorem pathTheorem : PathStatement := by
  intro G _ _ A B M T step
  exact paths_le A B M T step

end SumDominant
