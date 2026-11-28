import GroupSequencing.BinaryFiveStatement
import GroupSequencing.KernelBlocks
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
# Corollary 4.2: two path lists

If every set of at most `s` nonzero elements is sequenceable, then every set of
at most `2 s` nonzero elements is the concatenation of at most two path lists.
With Lemma 4.1 (`s = 7`) this covers sets of at most `14` elements.
-/

namespace GroupSequencing

open Finset

variable {G : Type*} [AddCommGroup G]

/-- An interval of a list, given by its position and its length. -/
private theorem interval_eq (u b v : List G) :
    ((u ++ b ++ v).drop u.length).take b.length = b := by
  simp

/-- A sequencing with a nonzero sum is a path list. -/
theorem openPath_of_goodOrder {xs : List G} (h : BinaryFive.GoodOrder xs) (hs : xs.sum ≠ 0) :
    OpenPath xs := by
  rintro u b v rfl hb
  by_cases hlt : b.length < (u ++ b ++ v).length
  · rw [← interval_eq u b v]
    exact h _ _ (List.length_pos_iff.2 hb) (by simp) hlt
  · have hu : u = [] := List.eq_nil_of_length_eq_zero (by simp at hlt; omega)
    have hv : v = [] := List.eq_nil_of_length_eq_zero (by simp at hlt; omega)
    simpa [hu, hv] using hs

/-- Without its first term, a sequencing is a path list. -/
theorem openPath_tail {a : G} {xs : List G} (h : BinaryFive.GoodOrder (a :: xs)) :
    OpenPath xs := by
  rintro u b v rfl hb
  have := h (u.length + 1) b.length (List.length_pos_iff.2 hb) (by simp; omega) (by simp; omega)
  simpa [List.drop_append, List.take_append] using this

theorem openPath_single {a : G} (ha : a ≠ 0) : OpenPath [a] := by
  intro u b v h hb
  rcases u with _ | ⟨_, _⟩ <;> rcases b with _ | ⟨_, _ | ⟨_, _⟩⟩ <;> simp_all

variable [DecidableEq G]

/-- The blocks of a set: at most two path lists that together list it. -/
def Blocks (X : Finset G) (n : ℕ) : Prop :=
  ∃ blocks : List (List G), blocks.length ≤ n ∧ blocks.flatten.Perm X.toList ∧
    ∀ w ∈ blocks, OpenPath w

private theorem sum_of_sequencing {X : Finset G} {xs : List G} (hnd : xs.Nodup)
    (hset : xs.toFinset = X) : xs.sum = ∑ a ∈ X, a := by
  rw [← hset, List.sum_toFinset _ hnd, List.map_id']

private theorem perm_of_sequencing {X : Finset G} {xs : List G} (hnd : xs.Nodup)
    (hset : xs.toFinset = X) : xs.Perm X.toList :=
  (List.perm_ext_iff_of_nodup hnd (nodup_toList X)).2 fun a => by
    rw [mem_toList, ← hset, List.mem_toFinset]

/-- A sequenceable set with a nonzero sum is one path list. -/
theorem blocks_one {X : Finset G} (h : BinaryFive.Sequenceable X) (hs : ∑ a ∈ X, a ≠ 0) :
    Blocks X 1 := by
  obtain ⟨xs, hnd, hset, hgood⟩ := h
  refine ⟨[xs], le_rfl, by simpa using perm_of_sequencing hnd hset, ?_⟩
  simp only [List.mem_singleton, forall_eq]
  exact openPath_of_goodOrder hgood (sum_of_sequencing hnd hset ▸ hs)

/-- A sequenceable set without `0` is at most two path lists. -/
theorem blocks_two {X : Finset G} (h : BinaryFive.Sequenceable X) (h0 : 0 ∉ X) : Blocks X 2 := by
  by_cases hs : ∑ a ∈ X, a = 0
  · obtain ⟨xs, hnd, hset, hgood⟩ := h
    rcases xs with _ | ⟨a, xs⟩
    · exact ⟨[], by simp, by simp [← hset], by simp⟩
    · refine ⟨[[a], xs], le_rfl, by simpa using perm_of_sequencing hnd hset, ?_⟩
      have ha : a ≠ 0 := fun h => h0 (by rw [← hset, ← h]; simp)
      simp only [List.mem_cons, List.mem_singleton, List.not_mem_nil, or_false, forall_eq_or_imp,
        forall_eq]
      exact ⟨openPath_single ha, openPath_tail hgood⟩
  · exact (blocks_one h hs).imp fun _ h => ⟨by omega, h.2⟩

/-- Corollary 4.2, for any bound `s ≥ 2` on the sequenceable sets. -/
theorem twoBlocks {s : ℕ} (hs : 2 ≤ s)
    (small : ∀ A : Finset G, 0 ∉ A → A.card ≤ s → BinaryFive.Sequenceable A)
    (X : Finset G) (hX : 0 ∉ X) (hc : X.card ≤ 2 * s) : Blocks X 2 := by
  by_cases hle : X.card ≤ s
  · exact blocks_two (small X hX hle) hX
  -- Split `X` into `D` with `|X| - s` elements and `X \ D` with `s` elements, both with nonzero sums.
  obtain ⟨F, hFX, hF⟩ := exists_subset_card_eq (s := X) (n := X.card - s - 1) (by omega)
  have hrest : (X \ F).card = s + 1 := by rw [card_sdiff_of_subset hFX, hF]; omega
  set bad := (X \ F).filter fun x => ∑ a ∈ F, a + x = 0 ∨ ∑ a ∈ F, a + x = ∑ a ∈ X, a
  have hbad : bad.card ≤ 2 := by
    have : bad ⊆ {-∑ a ∈ F, a, ∑ a ∈ X, a - ∑ a ∈ F, a} := fun x hx => by
      rcases (mem_filter.1 hx).2 with h | h
      · simp [eq_neg_of_add_eq_zero_right h]
      · simp [eq_sub_of_add_eq' h]
    exact (card_le_card this).trans (card_le_two)
  obtain ⟨x, hx, hxbad⟩ := exists_mem_notMem_of_card_lt_card (s := bad) (t := X \ F) (by omega)
  have hxX := (mem_sdiff.1 hx).1
  have hxF := (mem_sdiff.1 hx).2
  have hgood : ∑ a ∈ F, a + x ≠ 0 ∧ ∑ a ∈ F, a + x ≠ ∑ a ∈ X, a := by
    simpa [bad, mem_filter, hx, not_or] using hxbad
  set D := insert x F
  have hDX : D ⊆ X := insert_subset hxX hFX
  have hDsum : ∑ a ∈ D, a = ∑ a ∈ F, a + x := by rw [sum_insert hxF, add_comm]
  have hRsum : ∑ a ∈ X \ D, a = ∑ a ∈ X, a - ∑ a ∈ D, a := by
    rw [eq_sub_iff_add_eq, sum_sdiff hDX]
  have hDcard : D.card ≤ s := by rw [card_insert_of_notMem hxF]; omega
  have hRcard : (X \ D).card ≤ s := by rw [card_sdiff_of_subset hDX, card_insert_of_notMem hxF]; omega
  obtain ⟨bD, hlD, hpD, hoD⟩ := blocks_one (small D (fun h => hX (hDX h)) hDcard)
    (by rw [hDsum]; exact hgood.1)
  obtain ⟨bR, hlR, hpR, hoR⟩ := blocks_one (small (X \ D) (fun h => hX (mem_sdiff.1 h).1) hRcard)
    (by rw [hRsum, hDsum, sub_ne_zero]; exact hgood.2.symm)
  refine ⟨bD ++ bR, by simp; omega, ?_, fun w hw => (List.mem_append.1 hw).elim (hoD w) (hoR w)⟩
  rw [List.flatten_append]
  refine (hpD.append hpR).trans ((List.perm_ext_iff_of_nodup ?_ (nodup_toList X)).2 fun a => ?_)
  · refine List.nodup_append.2 ⟨nodup_toList _, nodup_toList _, fun a ha b hb hab => ?_⟩
    subst hab
    exact (mem_sdiff.1 (mem_toList.1 hb)).2 (mem_toList.1 ha)
  · simp only [List.mem_append, mem_toList, mem_sdiff]
    by_cases hd : a ∈ D
    · simp [hd, hDX hd]
    · simp [hd]

end GroupSequencing
