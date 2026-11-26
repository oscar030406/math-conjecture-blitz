import Mathlib.Data.List.Triplewise
import Mathlib.Data.List.Pairwise

namespace StackAvoidance

/-- A strict 231 occurrence is a subsequence x,y,z with z < x < y. -/
def Avoids231 (word : List Nat) : Prop :=
  word.Triplewise (fun x y z => ¬ (z < x ∧ x < y))

lemma high_first (W : List Nat) (a h : Nat) (high : a < h) :
    Avoids231 (h :: (W ++ [a])) ↔
      Avoids231 (W ++ [a]) ∧ (∀ y ∈ W, y ≤ h) := by
  unfold Avoids231
  rw [List.triplewise_cons]
  constructor
  · rintro ⟨head, tail⟩
    refine ⟨tail, ?_⟩
    intro y hy
    have ex := (List.pairwise_append.mp head).2.2 y hy a (by simp)
    omega
  · rintro ⟨tail, upper⟩
    refine ⟨List.pairwise_of_forall_mem_list ?_, tail⟩
    intro y hy z _ bad
    rcases List.mem_append.mp hy with hy | hy
    · have up := upper y hy
      omega
    · simp only [List.mem_singleton] at hy
      omega

lemma append_separated (L R : List Nat) (hl : Avoids231 L) (hr : Avoids231 R)
    (sep : ∀ x ∈ L, ∀ y ∈ R, x ≤ y) : Avoids231 (L ++ R) := by
  apply List.triplewise_append.mpr
  refine ⟨hl, hr, ?_, ?_⟩
  · intro x hx
    apply List.pairwise_of_forall_mem_list
    intro y _ z hz bad
    exact (Nat.not_lt.mpr (sep x hx z hz)) bad.1
  · intro z hz
    apply List.pairwise_of_forall_mem_list
    intro x hx y _ bad
    exact (Nat.not_lt.mpr (sep x hx z hz)) bad.1

lemma avoids_of_decreasing (W : List Nat) (desc : W.Pairwise (· > ·)) : Avoids231 W := by
  induction W with
  | nil => exact .nil
  | cons x W ih =>
    obtain ⟨h, ht⟩ := List.pairwise_cons.mp desc
    refine .cons (List.pairwise_of_forall_mem_list ?_) (ih ht)
    intro y hy z _ bad
    have := h y hy
    omega

/-- Split off one low block L and the following high letter h, with a last.
Iteration processes all high letters and all intervening low blocks. -/
theorem split_high (L W : List Nat) (a h : Nat)
    (low : ∀ x ∈ L, x < a) (high : a < h) (nd : (L ++ h :: W).Nodup) :
    Avoids231 (L ++ h :: (W ++ [a])) ↔
      Avoids231 L ∧ Avoids231 (W ++ [a]) ∧
      (∀ y ∈ W, y < h) ∧ (∀ x ∈ L, ∀ y ∈ W, x < y) := by
  constructor
  · intro ok
    obtain ⟨hl, hr, cross, _⟩ := List.triplewise_append.mp ok
    obtain ⟨hw, bound⟩ := (high_first W a h high).mp hr
    obtain ⟨_, hrest, sep⟩ := List.nodup_append.mp nd
    refine ⟨hl, hw, ?_, ?_⟩
    · intro y hy
      have ne : y ≠ h := fun e => (List.nodup_cons.mp hrest).1 (e ▸ hy)
      have := bound y hy
      omega
    · intro x hx y hy
      have hp := (List.pairwise_cons.mp (cross x hx)).1 y (List.mem_append_left _ hy)
      have := low x hx
      have := sep x hx y (.tail _ hy)
      omega
  · rintro ⟨hl, hw, bound, order⟩
    refine append_separated L _ hl ((high_first W a h high).mpr
      ⟨hw, fun y hy => Nat.le_of_lt (bound y hy)⟩) ?_
    intro x hx y hy
    have := low x hx
    rcases List.mem_cons.mp hy with rfl | hy
    · omega
    rcases List.mem_append.mp hy with hy | hy
    · exact Nat.le_of_lt (order x hx y hy)
    · simp only [List.mem_singleton] at hy
      omega

/-- A low subtree emits its least label last. Its full postorder avoids 231
exactly when it decreases, for every distinct choice of the other labels. -/
theorem least_last (W : List Nat) (r : Nat)
    (least : ∀ x ∈ W, r < x) (distinct : W.Nodup) :
    Avoids231 (W ++ [r]) ↔ (W ++ [r]).Pairwise (· > ·) := by
  constructor
  · intro ok
    have hp := (List.triplewise_append.mp ok).2.2.2 r (by simp)
    refine List.pairwise_append.mpr ⟨?_, by simp, ?_⟩
    · apply List.pairwise_iff_forall_sublist.mpr
      intro x y hs
      have notRise := List.pairwise_iff_forall_sublist.mp hp hs
      have hx := least x (hs.subset (by simp))
      have ne := List.pairwise_iff_forall_sublist.mp distinct hs
      omega
    · intro x hx y hy
      simpa only [List.mem_singleton.mp hy] using least x hx
  · exact avoids_of_decreasing _

/-- At a maximum of a distinct word, 231 avoidance splits into avoidance in both
subwords and strict separation of their labels. -/
theorem split_max (L R : List Nat) (k : Nat) (distinct : (L ++ k :: R).Nodup)
    (left : ∀ x ∈ L, x < k) (right : ∀ y ∈ R, y < k) :
    Avoids231 (L ++ k :: R) ↔
      Avoids231 L ∧ Avoids231 R ∧ (∀ x ∈ L, ∀ y ∈ R, x < y) := by
  constructor
  · intro ok
    obtain ⟨hl, hr, cross, _⟩ := List.triplewise_append.mp ok
    refine ⟨hl, (List.triplewise_cons.mp hr).2, ?_⟩
    intro x hx y hy
    have ex := (List.pairwise_cons.mp (cross x hx)).1 y hy
    have ne := (List.nodup_append.mp distinct).2.2 x hx y (List.mem_cons_of_mem _ hy)
    have := left x hx
    omega
  · rintro ⟨hl, hr, sep⟩
    have hk : Avoids231 (k :: R) := by
      apply List.triplewise_cons.mpr
      refine ⟨List.pairwise_of_forall_mem_list ?_, hr⟩
      intro y hy z _ bad
      have := right y hy
      omega
    apply append_separated _ _ hl hk
    intro x hx y hy
    rcases List.mem_cons.mp hy with rfl | hy
    · exact Nat.le_of_lt (left x hx)
    · exact Nat.le_of_lt (sep x hx y hy)

end StackAvoidance
