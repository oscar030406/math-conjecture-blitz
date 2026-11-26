import StackStatement
import StackAvoidance

/-! The two literal machines of `StackStatement` reduced to a postorder
traversal and to 231 avoidance. -/
namespace CyclicStack.StackMachine

/-- The order starting immediately after the pivot, with wraparound. -/
def Before (a x y : ℕ) : Prop :=
  (a < x ∧ y ≤ a) ∨ ((a < x ↔ a < y) ∧ x < y)

instance (a x y : ℕ) : Decidable (Before a x y) := by unfold Before; infer_instance

def monoOK (a x t : ℕ) (_ : List ℕ) : Bool := decide (Before a t x)

/-- Prepending an input letter inserts it on the left spine, above the first
root it precedes. The key order is independent of the stack implementation. -/
inductive Tree where
  | empty
  | node (left : Tree) (key : ℕ) (right : Tree)
deriving Repr, DecidableEq

namespace Tree

def inorder : Tree → List ℕ
  | .empty => []
  | .node l k r => l.inorder ++ k :: r.inorder

def post : Tree → List ℕ
  | .empty => []
  | .node l k r => l.post ++ r.post ++ [k]

def heap (a : ℕ) : Tree → Prop
  | .empty => True
  | .node l k r =>
    (∀ y ∈ l.inorder ++ r.inorder, Before a k y) ∧ l.heap a ∧ r.heap a

def prepend (a x : ℕ) : Tree → Tree
  | .empty => .node .empty x .empty
  | .node l k r =>
    if Before a k x then .node (prepend a x l) k r
    else .node .empty x (.node l k r)

end Tree

def cartesian (a : ℕ) (w : List ℕ) : Tree := w.foldr (Tree.prepend a) .empty

private lemma before_trans {a x y z : ℕ} (h : Before a x y) (k : Before a y z) :
    Before a x z := by unfold Before at *; omega

private lemma move_perm (ok : ℕ → ℕ → List ℕ → Bool) (x : ℕ) (s : List ℕ) :
    (drain (move ok x s)).Perm (x :: s) := by
  induction s with
  | nil => exact .refl _
  | cons t s ih =>
    cases ht : ok x t s with
    | true => simp [move, ht, drain]
    | false =>
      simpa [move, ht, drain] using (ih.cons t).trans (List.Perm.swap x t s)

private lemma run_perm (ok : ℕ → ℕ → List ℕ → Bool) (w s : List ℕ) :
    (drain (run ok w s)).Perm (w ++ s) := by
  induction w generalizing s with
  | nil => exact .refl _
  | cons x w ih =>
    let p := (move ok x s).1
    let r := (move ok x s).2
    change ((p ++ (run ok w r).1) ++ (run ok w r).2).Perm ((x :: w) ++ s)
    rw [List.append_assoc]
    calc
      ((p ++ ((run ok w r).1 ++ (run ok w r).2))).Perm (p ++ (w ++ r)) := (ih r).append_left p
      List.Perm _ (w ++ (p ++ r)) := by
        simpa only [← List.append_assoc] using
          (List.perm_append_comm (l₁ := p) (l₂ := w)).append_right r
      List.Perm _ (w ++ (x :: s)) := (move_perm ok x s).append_left w
      List.Perm _ ((x :: w) ++ s) := List.perm_middle

private lemma move_mem (ok : ℕ → ℕ → List ℕ → Bool) (x : ℕ) (s : List ℕ) :
    ∀ y ∈ (move ok x s).2, y = x ∨ y ∈ s := fun _ hy =>
  List.mem_cons.mp ((move_perm ok x s).mem_iff.mp (List.mem_append_right _ hy))

private lemma above_stack (a x t : ℕ) (s : List ℕ)
    (hord : (t :: s).Pairwise (fun y z => Before a z y)) (hb : Before a t x) :
    ∀ y ∈ t :: s, Before a y x := by
  intro y hy
  rcases List.mem_cons.mp hy with rfl | hy
  · exact hb
  · exact before_trans ((List.pairwise_cons.mp hord).1 y hy) hb

private lemma legal_iff (a x t : ℕ) (s : List ℕ)
    (hord : (t :: s).Pairwise (fun y z => Before a z y))
    (ha : a ∉ t :: s) (hx : x ∉ t :: s) :
    ((t :: s ++ [a]).Pairwise (fun y z => ¬ Cyc x y z)) ↔ Before a t x := by
  have hat : a ≠ t := fun he => ha (by simp [he])
  have hxt : x ≠ t := fun he => hx (by simp [he])
  constructor
  · intro h
    have hk := (List.pairwise_cons.mp h).1 a (by simp)
    unfold Before; unfold Cyc at hk; omega
  · intro hb
    have hAll := above_stack a x t s hord hb
    change ((t :: s) ++ [a]).Pairwise _
    rw [List.pairwise_append]
    refine ⟨hord.imp_of_mem ?_, by simp, ?_⟩
    · intro y z hy _ hz
      have hyx := hAll y hy
      unfold Before at hz hyx; unfold Cyc; omega
    · intro y hy z hz
      have hya : y ≠ a := fun eq => ha (eq ▸ hy)
      have hyx := hAll y hy
      simp only [List.mem_singleton] at hz
      subst z
      unfold Before at hyx; unfold Cyc; omega

private lemma step_spec (a x : ℕ) (s : List ℕ)
    (hord : s.Pairwise (fun y z => Before a z y))
    (ha : a ∉ s) (hx : x ∉ s) :
    move literalOK x (s ++ [a]) =
      ((move (monoOK a) x s).1, (move (monoOK a) x s).2 ++ [a]) ∧
    (move (monoOK a) x s).2.Pairwise (fun y z => Before a z y) := by
  induction s with
  | nil => simp [move, literalOK]
  | cons t s ih =>
    have hh := legal_iff a x t s hord ha hx
    by_cases hb : Before a t x
    · have hp : literalOK x t (s ++ [a]) = true := decide_eq_true (hh.mpr hb)
      simp only [List.cons_append, move, hp, monoOK, hb, decide_true, ↓reduceIte]
      exact ⟨trivial, List.pairwise_cons.mpr ⟨above_stack a x t s hord hb, hord⟩⟩
    · have hp : literalOK x t (s ++ [a]) = false := decide_eq_false (mt hh.mp hb)
      obtain ⟨he, ho⟩ := ih (List.pairwise_cons.mp hord).2
        (fun h => ha (List.mem_cons_of_mem t h)) (fun h => hx (List.mem_cons_of_mem t h))
      simp [List.cons_append, move, monoOK, hb, hp, he, ho]

private lemma run_literal (a : ℕ) (w s : List ℕ) (hw : (a :: w).Nodup)
    (hord : s.Pairwise (fun y z => Before a z y))
    (ha : a ∉ s) (hd : ∀ y ∈ w, y ∉ s) :
    run literalOK w (s ++ [a]) =
      ((run (monoOK a) w s).1, (run (monoOK a) w s).2 ++ [a]) := by
  induction w generalizing s with
  | nil => rfl
  | cons x w ih =>
    obtain ⟨haw, hww⟩ := List.nodup_cons.mp hw
    have hax : a ≠ x := fun he => haw (by simp [he])
    have haw' : a ∉ w := fun hm => haw (List.mem_cons_of_mem x hm)
    obtain ⟨hxw, hw⟩ := List.nodup_cons.mp hww
    obtain ⟨he, ho⟩ := step_spec a x s hord ha (hd x (by simp))
    have hr := ih (move (monoOK a) x s).2 (List.nodup_cons.mpr ⟨haw', hw⟩) ho
      (fun hm => (move_mem _ _ _ _ hm).elim hax ha)
      (fun y hy hm => (move_mem _ _ _ _ hm).elim
        (fun eq => hxw (eq ▸ hy)) (hd y (List.mem_cons_of_mem x hy)))
    simp [run, he, hr]

theorem firstStack_eq_monotone (a : ℕ) (w : List ℕ) (h : (a :: w).Nodup) :
    firstStack (a :: w) = drain (run (monoOK a) w []) ++ [a] := by
  have he := run_literal a w [] h (by simp) (by simp) (by simp)
  simpa [run, move, firstStack, drain, List.append_assoc] using congrArg drain he

private lemma inorder_prepend (a x : ℕ) (t : Tree) :
    (t.prepend a x).inorder = x :: t.inorder := by
  induction t with
  | empty => rfl
  | node l k r ih _ =>
    by_cases hb : Before a k x <;> simp [Tree.prepend, Tree.inorder, hb, ih]

private lemma heap_prepend (a x : ℕ) (t : Tree) (hh : t.heap a) (hx : x ∉ t.inorder) :
    (t.prepend a x).heap a := by
  induction t with
  | empty => simp [Tree.prepend, Tree.heap, Tree.inorder]
  | node l k r ih _ =>
    obtain ⟨hroot, hl, hr⟩ := hh
    have hne : x ≠ k := fun eq => hx (by simp [Tree.inorder, eq])
    by_cases hb : Before a k x
    · simp only [Tree.prepend, hb, ↓reduceIte, Tree.heap, inorder_prepend]
      refine ⟨?_, ih hl (fun h => hx (by simp [Tree.inorder, h])), hr⟩
      intro y hy
      rcases List.mem_cons.mp hy with eq | hm
      · simpa [eq] using hb
      · exact hroot y hm
    · have hxk : Before a x k := by unfold Before at *; omega
      simp only [Tree.prepend, hb, ↓reduceIte, Tree.heap, Tree.inorder, List.nil_append]
      refine ⟨?_, trivial, hroot, hl, hr⟩
      intro y hy
      rcases List.mem_append.mp hy with h | h
      · exact before_trans hxk (hroot y (List.mem_append_left _ h))
      · rcases List.mem_cons.mp h with rfl | h
        · exact hxk
        · exact before_trans hxk (hroot y (List.mem_append_right _ h))

theorem cartesian_spec (a : ℕ) (w : List ℕ) (h : w.Nodup) :
    (cartesian a w).inorder = w ∧ (cartesian a w).heap a := by
  induction w with
  | nil => exact ⟨rfl, trivial⟩
  | cons x w ih =>
    obtain ⟨hx, hw⟩ := List.nodup_cons.mp h
    obtain ⟨he, ho⟩ := ih hw
    change (Tree.prepend a x (cartesian a w)).inorder = _ ∧ _
    refine ⟨by rw [inorder_prepend, he], heap_prepend a x (cartesian a w) ho ?_⟩
    rwa [he]

private lemma run_append (ok : ℕ → ℕ → List ℕ → Bool) (u v s : List ℕ) :
    run ok (u ++ v) s =
      ((run ok u s).1 ++ (run ok v (run ok u s).2).1,
       (run ok v (run ok u s).2).2) := by
  induction u generalizing s with
  | nil => simp [run]
  | cons x u ih => simp [run, ih, List.append_assoc]

/-- A lower boundary stays on the stack while larger letters are read. -/
private lemma move_floor (stop : ℕ → ℕ → Bool) (b x : ℕ) (s : List ℕ) (hb : stop x b = true) :
    move (fun z t _ => stop z t) x (s ++ [b]) =
      ((move (fun z t _ => stop z t) x s).1, (move (fun z t _ => stop z t) x s).2 ++ [b]) := by
  induction s with
  | nil => simp [move, hb]
  | cons t s ih =>
    cases ht : stop x t <;> simp [move, ht, ih]

private lemma run_floor (stop : ℕ → ℕ → Bool) (b : ℕ) (w s : List ℕ)
    (hb : ∀ x ∈ w, stop x b = true) :
    run (fun z t _ => stop z t) w (s ++ [b]) =
      ((run (fun z t _ => stop z t) w s).1, (run (fun z t _ => stop z t) w s).2 ++ [b]) := by
  induction w generalizing s with
  | nil => rfl
  | cons x w ih =>
    have hx := hb x (by simp)
    have hw := ih (move (fun z t _ => stop z t) x s).2 (fun y hy => hb y (List.mem_cons_of_mem x hy))
    simp [run, move_floor _ _ _ _ hx, hw]

private lemma move_flush (stop : ℕ → ℕ → Bool) (k : ℕ) (s : List ℕ)
    (hb : ∀ y ∈ s, stop k y = false) :
    move (fun z t _ => stop z t) k s = (s, [k]) := by
  induction s with
  | nil => rfl
  | cons t s ih =>
    have ht := hb t (by simp)
    simp [move, ht, ih (fun y hy => hb y (List.mem_cons_of_mem t hy))]

private lemma drain_split (stop : ℕ → ℕ → Bool) (k : ℕ) (l r : List ℕ)
    (hl : ∀ y ∈ l, stop k y = false) (hr : ∀ y ∈ r, stop y k = true) :
    drain (run (fun x t _ => stop x t) (l ++ k :: r) []) =
      drain (run (fun x t _ => stop x t) l []) ++ drain (run (fun x t _ => stop x t) r []) ++ [k] := by
  have flush := move_flush stop k (run (fun x t _ => stop x t) l []).2 (by
    intro y hy
    have hm := (run_perm _ l []).mem_iff.mp (List.mem_append_right _ hy)
    exact hl y (by simpa using hm))
  have floor := run_floor stop k r [] hr
  simp only [List.nil_append] at floor
  rw [run_append]
  simp only [run, flush, floor, drain, List.append_assoc]

/-- At each subtree root the left stack flushes. The right subtree runs above
that root, which is emitted after both subtrees. -/
theorem monotone_inorder (a : ℕ) (t : Tree) (hh : t.heap a) :
    drain (run (monoOK a) t.inorder []) = t.post := by
  induction t with
  | empty => rfl
  | node l k r il ir =>
    obtain ⟨hb, hl, hr⟩ := hh
    have split := drain_split (fun x t => decide (Before a t x)) k l.inorder r.inorder (by
      intro y hy
      have hky := hb y (List.mem_append_left _ hy)
      apply decide_eq_false; unfold Before at *; omega)
      (fun y hy => decide_eq_true (hb y (List.mem_append_right _ hy)))
    change drain (run (monoOK a) (l.inorder ++ k :: r.inorder) []) = _
    change drain (run (monoOK a) _ []) =
      drain (run (monoOK a) l.inorder []) ++ drain (run (monoOK a) r.inorder []) ++ [k] at split
    rw [il hl, ir hr] at split
    exact split

theorem firstStack_eq_post (a : ℕ) (w : List ℕ) (h : (a :: w).Nodup) :
    firstStack (a :: w) = (cartesian a w).post ++ [a] := by
  obtain ⟨he, ho⟩ := cartesian_spec a w (List.nodup_cons.mp h).2
  have ht := monotone_inorder a (cartesian a w) ho
  rw [he] at ht
  rw [firstStack_eq_monotone a w h, ht]

private lemma prepend_root (a x : ℕ) (t : Tree) (h : ∀ y ∈ t.inorder, Before a x y) :
    t.prepend a x = .node .empty x t := by
  cases t with
  | empty => rfl
  | node l k r =>
    have hx := h k (by simp [Tree.inorder])
    have hn : ¬ Before a k x := by unfold Before at *; omega
    simp [Tree.prepend, hn]

private lemma foldr_above (a k : ℕ) (r : Tree) (w : List ℕ)
    (hb : ∀ y ∈ w, Before a k y) :
    w.foldr (Tree.prepend a) (.node .empty k r) = .node (cartesian a w) k r := by
  induction w with
  | nil => rfl
  | cons x w ih =>
    have xh := hb x (by simp)
    have wh := ih (fun y hy => hb y (List.mem_cons_of_mem x hy))
    simp only [List.foldr_cons, wh, Tree.prepend, xh, ↓reduceIte]
    rfl

/-- Inorder reading recovers the input, and this inverse recovers every
strict min-heap tree, as required when counting trees in place of words. -/
theorem cartesian_inorder (a : ℕ) (t : Tree) (h : t.heap a) :
    cartesian a t.inorder = t := by
  induction t with
  | empty => rfl
  | node l k r il ir =>
    obtain ⟨hb, hl, hr⟩ := h
    have hleft := foldr_above a k r l.inorder (fun y hy => hb y (List.mem_append_left _ hy))
    have hright := prepend_root a k r (fun y hy => hb y (List.mem_append_right _ hy))
    unfold cartesian
    simp only [Tree.inorder, List.foldr_append, List.foldr_cons]
    change l.inorder.foldr (Tree.prepend a) ((cartesian a r.inorder).prepend a k) = _
    rw [ir hr, hright, hleft, il hl]

theorem firstStack_perm (w : List ℕ) : (firstStack w).Perm w := by
  simpa only [firstStack, List.append_nil] using run_perm literalOK w []

theorem westStack_perm (w : List ℕ) : (westStack w).Perm w := by
  simpa only [westStack, List.append_nil] using run_perm westOK w []

private lemma split_at_max (w : List ℕ) (h : w.Nodup) (hn : w ≠ []) :
    ∃ (l : List ℕ) (k : ℕ) (r : List ℕ), w = l ++ k :: r ∧
      (∀ y ∈ l, y < k) ∧ (∀ y ∈ r, y < k) := by
  let k := w.max hn
  obtain ⟨l, r, he⟩ := List.append_of_mem (List.max_mem hn)
  refine ⟨l, k, r, he, ?_⟩
  have hh : (l ++ k :: r).Nodup := he ▸ h
  obtain ⟨_, hkr, hd⟩ := List.nodup_append.mp hh
  have hm : ∀ y ∈ l ++ k :: r, y ≤ k := by
    intro y hy
    exact List.le_max_of_mem (he.symm ▸ hy : y ∈ w)
  constructor
  · intro y hy
    exact lt_of_le_of_ne (hm y (List.mem_append_left _ hy)) (hd y hy k (by simp))
  · intro y hy
    refine lt_of_le_of_ne (hm y (List.mem_append_right _ (List.mem_cons_of_mem k hy))) ?_
    intro eq
    exact (List.nodup_cons.mp hkr).1 (eq ▸ hy)

theorem west_sorted_iff (w : List ℕ) (h : w.Nodup) :
    (westStack w).Pairwise (· < ·) ↔ StackAvoidance.Avoids231 w := by
  by_cases empty : w = []
  · subst w
    simp [westStack, drain, run, StackAvoidance.Avoids231]
  obtain ⟨l, k, r, he, left, right⟩ := split_at_max w h empty
  have distinct : (l ++ k :: r).Nodup := he ▸ h
  obtain ⟨hl, hkr, _⟩ := List.nodup_append.mp distinct
  have wl := west_sorted_iff l hl
  have wr := west_sorted_iff r (List.nodup_cons.mp hkr).2
  have split : westStack (l ++ k :: r) = westStack l ++ westStack r ++ [k] := by
    apply drain_split (fun x t => decide (x < t))
    · intro y hy; exact decide_eq_false (Nat.not_lt_of_ge (left y hy).le)
    · intro y hy; exact decide_eq_true (right y hy)
  rw [he, split, StackAvoidance.split_max l r k distinct left right]
  have bound : ∀ x ∈ westStack l ++ westStack r, ∀ y ∈ [k], x < y := by
    intro x hx y hy
    simp only [List.mem_singleton] at hy
    subst y
    rcases List.mem_append.mp hx with hx | hx
    · exact left x ((westStack_perm l).mem_iff.mp hx)
    · exact right x ((westStack_perm r).mem_iff.mp hx)
  simp only [List.pairwise_append, List.pairwise_singleton, wl, wr,
    (westStack_perm l).mem_iff, (westStack_perm r).mem_iff]
  exact ⟨And.left, fun old => ⟨old, trivial, bound⟩⟩
termination_by w.length
decreasing_by all_goals rw [he]; simp <;> omega

/-- Apply West's criterion directly to the first machine's output. -/
theorem twoStack_sorted_iff (w : List ℕ) (h : w.Nodup) :
    (westStack (firstStack w)).Pairwise (· < ·) ↔ StackAvoidance.Avoids231 (firstStack w) :=
  west_sorted_iff _ ((firstStack_perm w).nodup_iff.mpr h)

/-- On a permutation of 1,...,n the identity comparison used by literalCount
is equivalent to the usual avoidance predicate. -/
theorem literal_success_iff (n : ℕ) (w : List ℕ) (h : w.Perm (List.range' 1 n)) :
    westStack (firstStack w) = List.range' 1 n ↔ StackAvoidance.Avoids231 (firstStack w) := by
  have nd : w.Nodup := h.nodup_iff.mpr (List.nodup_range' 1)
  have sorted : (List.range' 1 n).Pairwise (· < ·) := List.pairwise_lt_range' 1
  rw [← twoStack_sorted_iff w nd]
  constructor
  · intro eq; simpa only [eq] using sorted
  · intro ok
    exact List.Perm.eq_of_pairwise (fun _ _ _ _ h₁ h₂ => by omega) ok sorted
      ((westStack_perm _).trans ((firstStack_perm w).trans h))

theorem literal_success_iff_post (n a : ℕ) (w : List ℕ) (h : (a :: w).Perm (List.range' 1 n)) :
    westStack (firstStack (a :: w)) = List.range' 1 n ↔
      StackAvoidance.Avoids231 ((cartesian a w).post ++ [a]) := by
  rw [literal_success_iff n _ h, firstStack_eq_post a w (h.nodup_iff.mpr (List.nodup_range' 1))]

end CyclicStack.StackMachine
