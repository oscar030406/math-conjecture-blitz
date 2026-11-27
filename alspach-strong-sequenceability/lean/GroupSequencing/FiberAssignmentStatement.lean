import Mathlib.Data.Finset.Card

namespace GroupSequencing

/-- Assign slots from left to right. Each constraint on a slot forbids one value
determined by earlier slots. The slot has more choices than constraints. -/
def FiberAssignmentStatement : Prop :=
  ∀ {A J : Type} [Inhabited A] [DecidableEq A]
    (n : ℕ) (choices : ℕ → Finset A) (constraints : ℕ → Finset J)
    (forbidden : ℕ → J → (ℕ → A) → A),
    (∀ i < n, (constraints i).card < (choices i).card) →
    (∀ i < n, ∀ j ∈ constraints i, ∀ x y : ℕ → A,
      (∀ h < i, x h = y h) → forbidden i j x = forbidden i j y) →
    ∃ x : ℕ → A, ∀ i < n, x i ∈ choices i ∧ ∀ j ∈ constraints i, x i ≠ forbidden i j x

end GroupSequencing
