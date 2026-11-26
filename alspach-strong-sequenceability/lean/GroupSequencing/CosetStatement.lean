import GroupSequencing.WeaveStatement

namespace GroupSequencing

/-- The kernel contributes fewer than 2^(m+1) terms. All m other terms have
the same image c, and none of c, 2c, ..., mc vanishes. The ordering lists ys
in the given order, as a sublist. -/
def CosetStatement : Prop :=
  ∀ {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (f : G →+ Q) (c : Q)
    (K : Finset G) (ys : List G),
    0 ∉ K → (∀ x ∈ K, f x = 0) → (∀ y ∈ ys, f y = c) →
    (∀ j : ℕ, 0 < j → j ≤ ys.length → j • c ≠ 0) →
    K.card < 2 ^ (ys.length + 1) →
    ∃ w : List G, w.Perm (K.toList ++ ys) ∧ ys.Sublist w ∧ OpenPath w

end GroupSequencing
