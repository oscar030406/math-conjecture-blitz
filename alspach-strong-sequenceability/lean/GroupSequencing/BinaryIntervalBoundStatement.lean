import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic

namespace GroupSequencing.BinaryIntervalBound

/-- The binary Krawtchouk polynomial of degree `r` at weight `j` in length 21. -/
def krawtchouk (r j : ℕ) : ℤ :=
  ((List.range (r + 1)).map (fun t =>
    (-1 : ℤ) ^ t * (Nat.choose j t : ℤ) * (Nat.choose (21 - j) (r - t) : ℤ))).sum

/-- The numerator of the majorant, with denominator 260000. -/
def numerator (j : ℕ) : ℤ :=
  226 + 28 * krawtchouk 1 j + 20 * krawtchouk 2 j - krawtchouk 17 j

/-- For weights 3 through 19, the majorant bounds the interval probability
`22 / choose 22 j`. Weight 21 has no proper interval. The empty word and
the possible word of weight 20 contribute the two endpoint corrections.
The last two comparisons give the bound 2706563 / 2730000 on the union
probability when the binary relation code has at most 2^10 words. -/
def BinaryIntervalBoundStatement : Prop :=
  (∀ j : Fin 22, 3 ≤ j.val → j.val ≤ 19 →
    22 * 260000 ≤ numerator j.val * (Nat.choose 22 j.val : ℤ)) ∧
  numerator 0 = -971 ∧
  numerator 20 = -611 ∧
  numerator 21 = 9823 ∧
  (21 * ((2 : ℤ) ^ 10 * 226 - numerator 0 - numerator 20) + 2 * 260000) *
      2730000 = 2706563 * (21 * 260000) ∧
  (2706563 : ℤ) < 2730000

end GroupSequencing.BinaryIntervalBound
