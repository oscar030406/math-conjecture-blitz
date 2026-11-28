import Mathlib.Data.Matrix.Mul
import Mathlib.Algebra.Order.Ring.Rat

namespace FugledeNine

/-- Two orthogonal changes of basis give four nonzero corners at common indices. -/
def WalshRectangleStatement : Prop :=
  ∀ A U V : Matrix (Fin 4) (Fin 4) ℚ, A ≠ 0 →
    U.transpose * U = 1 → V * V.transpose = 1 →
    ∃ i j k l, A i j ≠ 0 ∧ (U * A) k j ≠ 0 ∧
      (A * V) i l ≠ 0 ∧ (U * A * V) k l ≠ 0

end FugledeNine
