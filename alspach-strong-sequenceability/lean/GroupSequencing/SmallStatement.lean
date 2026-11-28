import GroupSequencing.BinaryFiveStatement

namespace GroupSequencing

/-- Lemma 4.1: in every abelian group, every set of at most seven nonzero
elements is sequenceable. -/
def SmallStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] [DecidableEq G] (A : Finset G),
    0 ∉ A → A.card ≤ 7 → BinaryFive.Sequenceable A

end GroupSequencing
