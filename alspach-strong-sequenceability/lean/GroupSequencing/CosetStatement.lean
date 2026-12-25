import GroupSequencing.SmallStatement
import GroupSequencing.WeaveStatement

namespace GroupSequencing

/-- Theorem B. The `m ≥ 1` terms of `ys` have the same image `c`, and none of
`c, 2c, ..., mc` vanishes. The kernel contributes fewer than `15 * 2 ^ (m - 1)`
terms. The ordering lists `ys` in the given order, as a sublist. -/
def CosetStatement : Prop :=
  ∀ {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (f : G →+ Q) (c : Q)
    (K : Finset G) (ys : List G),
    0 ∉ K → (∀ x ∈ K, f x = 0) → (∀ y ∈ ys, f y = c) →
    (∀ j : ℕ, 0 < j → j ≤ ys.length → j • c ≠ 0) →
    0 < ys.length → K.card < 15 * 2 ^ (ys.length - 1) →
    ∃ w : List G, w.Perm (K.toList ++ ys) ∧ ys.Sublist w ∧ OpenPath w

/-- Theorem B with the bound `(2 * s + 1) * 2 ^ (m - 1)`, for every `s ≥ 2` such that
every set of at most `s` nonzero elements is sequenceable. With `s = 7` this is
`CosetStatement`; Theorem G of the paper gives `s = 13`. -/
def CosetOfSmallStatement : Prop :=
  ∀ s : ℕ, 2 ≤ s →
  (∀ {G : Type} [AddCommGroup G] [DecidableEq G] (A : Finset G),
    0 ∉ A → A.card ≤ s → BinaryFive.Sequenceable A) →
  ∀ {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (f : G →+ Q) (c : Q)
    (K : Finset G) (ys : List G),
    0 ∉ K → (∀ x ∈ K, f x = 0) → (∀ y ∈ ys, f y = c) →
    (∀ j : ℕ, 0 < j → j ≤ ys.length → j • c ≠ 0) →
    0 < ys.length → K.card < (2 * s + 1) * 2 ^ (ys.length - 1) →
    ∃ w : List G, w.Perm (K.toList ++ ys) ∧ ys.Sublist w ∧ OpenPath w

end GroupSequencing
