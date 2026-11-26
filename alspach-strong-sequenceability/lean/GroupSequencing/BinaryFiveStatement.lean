import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Nodup

namespace BinaryFive

/-- Every nonempty contiguous proper interval has nonzero sum. -/
def GoodOrder {G : Type*} [AddCommGroup G] (xs : List G) : Prop :=
  ∀ i n : ℕ, 0 < n → i + n ≤ xs.length → n < xs.length →
    ((xs.drop i).take n).sum ≠ 0

/-- A finite set has an ordering that satisfies `GoodOrder`. -/
def Sequenceable {G : Type*} [AddCommGroup G] [DecidableEq G] (A : Finset G) : Prop :=
  ∃ xs : List G, xs.Nodup ∧ xs.toFinset = A ∧ GoodOrder xs

/-- Covering by extensions and complements: sequencings of the representatives
and of their complements make every subset of `U` sequenceable. -/
def SequenceableByExtensionsStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] [DecidableEq G] (U : Finset G) (N : ℕ)
    (R : ℕ → Finset G → Prop),
    U.card ≤ 2 * N + 1 →
    (∀ e : G ≃+ G, U.image e = U) →
    R 0 ∅ →
    (∀ n < N, ∀ B : Finset G, R n B → ∀ b ∈ U, b ∉ B →
      ∃ e : G ≃+ G, R (n + 1) ((insert b B).image e)) →
    (∀ n B, R n B → Sequenceable B ∧ Sequenceable (U \ B)) →
    ∀ A : Finset G, A ⊆ U → Sequenceable A

end BinaryFive
