import GroupSequencing.RotationStatement
import Mathlib.GroupTheory.OrderOfElement

namespace GroupSequencing

/-- If every term has the same image of order `q` and the list has length at
most `2 * q`, it suffices to check proper intervals of length `q`. -/
def CosetShortCheckStatement : Prop :=
  ∀ {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (f : G →+ Q) (c : Q)
    (xs : List G),
    2 ≤ addOrderOf c → xs.length ≤ 2 * addOrderOf c → (∀ x ∈ xs, f x = c) →
    (∀ u b v : List G, xs = u ++ b ++ v → b.length = addOrderOf c →
      (u ≠ [] ∨ v ≠ []) → b.sum ≠ 0) →
    Sequencing xs

end GroupSequencing
