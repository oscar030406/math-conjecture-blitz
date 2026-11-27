import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots

namespace GroupSequencing

/-- Scaling nonzero seed vertices with distinct m-th powers by every power
of a primitive m-th root gives pairwise distinct vertices. -/
def ScalarPolygonStatement : Prop :=
  ∀ {F I : Type} [CommGroupWithZero F] (m : ℕ) (ζ : F) (seed : I → F),
    IsPrimitiveRoot ζ m → (∀ i, seed i ≠ 0) →
    Function.Injective (fun i => seed i ^ m) →
    Function.Injective (fun p : I × Fin m => ζ ^ (p.2 : ℕ) * seed p.1)

end GroupSequencing
