import GroupSequencing.AppendPrefixStatement

namespace GroupSequencing

/-- Swapping two distinct adjacent steps of a path with distinct prefix sums
gives an ordering that avoids the vertex between those steps. -/
def AvoidVertexStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] (l : List G) (a b : G) (r : List G),
    a ≠ b → DistinctPrefixSums (l ++ a :: b :: r) →
    ∀ i : ℕ, i ≤ (l ++ b :: a :: r).length →
      ((l ++ b :: a :: r).take i).sum ≠ l.sum + a

end GroupSequencing
