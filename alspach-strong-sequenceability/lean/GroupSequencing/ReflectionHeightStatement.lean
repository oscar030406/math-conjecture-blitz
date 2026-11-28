import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.Module.NatInt
import Mathlib.Algebra.Group.Hom.Defs

namespace GroupSequencing

/-- A reflection pairs the chosen lifts to the same sum. Invariant integer
weights of total two force their weighted sum to equal that common value
if the discrepancy lies in a kernel without elements of order two. -/
def ReflectionHeightStatement : Prop :=
  ∀ {I G Q : Type} [Fintype I] [AddCommGroup G] [AddCommGroup Q]
    (π : G →+ Q) (j : I ≃ I) (c : I → ℤ) (s : I → G) (g : G),
    (∀ x, π x = 0 → x + x = 0 → x = 0) →
    (∀ i, c (j i) = c i) → (∀ i, s i + s (j i) = g) →
    (∑ i, c i) = 2 → π (∑ i, c i • s i) = π g →
    (∑ i, c i • s i) = g

end GroupSequencing
