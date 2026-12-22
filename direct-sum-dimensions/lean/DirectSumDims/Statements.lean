import Mathlib.Data.Fintype.Pi

/-!
# Frozen statement

Definitions of the direct sum of two classes, of pseudo-cubes and of DS shattering, followed by the
statement that the Lean proof checks: the construction behind the lower bound for the DS dimension
of a direct sum (Theorem 3.5 of the paper).
-/

namespace DirectSumDims

/-- The direct sum `F ⊗ G`: the functions `(x₁, x₂) ↦ (f x₁, g x₂)` with `f ∈ F`, `g ∈ G`. -/
def directSum {X₁ X₂ Y₁ Y₂ : Type*} (F : Set (X₁ → Y₁)) (G : Set (X₂ → Y₂)) :
    Set (X₁ × X₂ → Y₁ × Y₂) :=
  {h | ∃ f ∈ F, ∃ g ∈ G, ∀ s, h s = (f s.1, g s.2)}

/-- A pseudo-cube on `S`: a finite nonempty set of functions in which every element `p` has, for
every point `x ∈ S`, an element `q` with `q x ≠ p x` that agrees with `p` on the rest of `S`. -/
def IsPseudoCube {X Y : Type*} (S : Finset X) (P : Finset (X → Y)) : Prop :=
  P.Nonempty ∧ ∀ p ∈ P, ∀ x ∈ S, ∃ q ∈ P, q x ≠ p x ∧ ∀ z ∈ S, z ≠ x → q z = p z

/-- `H` DS-shatters `S` if a pseudo-cube on `S` consists of functions that agree on `S` with
members of `H`. -/
def DSShatters {X Y : Type*} (H : Set (X → Y)) (S : Finset X) : Prop :=
  ∃ P : Finset (X → Y), IsPseudoCube S P ∧ ∀ p ∈ P, ∃ h ∈ H, ∀ x ∈ S, h x = p x

/-- The lower bound for the DS dimension of a direct sum: for `0 < h` and `k < h (φ - h)` there are
finite classes `F` and `G` that DS-shatter no set of more than `k + φ - 1` and `k + φ - 1 + e`
points, whose direct sum DS-shatters `3 k + e` points. -/
def DSLowerStatement : Prop :=
  ∀ h k φ e : ℕ, 0 < h → k < h * (φ - h) →
    ∃ (X₁ X₂ Y : Type) (_ : Fintype X₁) (_ : Fintype X₂) (_ : Fintype Y) (F : Set (X₁ → Y))
      (G : Set (X₂ → Y)), (∀ S, DSShatters F S → S.card ≤ k + φ - 1) ∧
        (∀ S, DSShatters G S → S.card ≤ k + φ - 1 + e) ∧
        ∃ S : Finset (X₁ × X₂), S.card = 3 * k + e ∧ DSShatters (directSum F G) S

end DirectSumDims
