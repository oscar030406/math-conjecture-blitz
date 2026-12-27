import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.NAry
import Mathlib.Data.Int.Interval

/-!
Statements about the numbers of sums and differences of a set `A` of integers in `[0, n-1]`.
The set misses at most `r` elements of this interval when `n ≤ A.card + r`.
-/

namespace SumDominant

open Finset

/-- Lemma 6.1: sums `x + y + z` in `T` whose part `x + y` lies in a small set `M`. -/
def PathStatement : Prop :=
  ∀ (G : Type) [AddCommGroup G] [DecidableEq G] (A B M T : Finset G),
    (∀ x ∈ A, ∀ y ∈ B, ∀ z ∈ B, x + y + z ∈ T → x + y ∈ M) →
    2 * (∑ x ∈ A, (T.filter (fun t => t - x ∈ image₂ (· + ·) B B)).card) ≤
      M.card * (M.card + A.card)

/-- Proposition 6.2 for subsets of an interval, with `δ = r - (|A + A| - |A - A|)`.
Negative differences count as zero. -/
def LossStatement : Prop :=
  ∀ r n : ℕ, 1 ≤ r → 4 * r ≤ n →
    ∀ A : Finset ℤ, A ⊆ Icc 0 ((n : ℤ) - 1) → n ≤ A.card + r →
      let δ := (image₂ (· - ·) A A).card + r - (image₂ (· + ·) A A).card
      64 * (r - 2 * δ) ^ 3 ≤ 9 * δ ^ 4

/-- Proposition 6.3 for subsets of an interval. -/
def ConstructionStatement : Prop :=
  ∀ r b n : ℕ, 1 ≤ r → r ≤ 2 * b ^ 4 → 4 * r ≤ n →
    ∃ A : Finset ℤ, A ⊆ Icc 0 ((n : ℤ) - 1) ∧ 0 ∈ A ∧ (n : ℤ) - 1 ∈ A ∧ n ≤ A.card + r ∧
      (image₂ (· - ·) A A).card + r ≤ (image₂ (· + ·) A A).card + 8 * b ^ 3

/-- Proposition 5.3 for subsets of an interval. -/
def RangeStatement : Prop :=
  ∀ c n : ℕ, 29 ≤ c → 4 * (3 * c + 3) ≤ n →
    ∃ A : Finset ℤ, A ⊆ Icc 0 ((n : ℤ) - 1) ∧ 0 ∈ A ∧ (n : ℤ) - 1 ∈ A ∧
      n ≤ A.card + (3 * c + 3) ∧
      (image₂ (· - ·) A A).card + c ≤ (image₂ (· + ·) A A).card

end SumDominant
