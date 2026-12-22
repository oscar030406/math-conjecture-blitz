import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fin.VecNotation
import Mathlib.Data.Finset.Prod

/-!
# Frozen statements

Definitions of the product class, of pseudo-cubes and DS shattering, and of VC shattering for
families of finite sets, followed by the three finite statements that the Lean proofs check:
Proposition 5.1 (with `k = k' = 1`), Example 5.5 and Example 6.4 of the paper.
-/

namespace DirectSumDims

/-- The product class `F ⊗ G`: the functions `(x₁, x₂) ↦ (f x₁, g x₂)` with `f ∈ F`, `g ∈ G`. -/
def prod {X₁ X₂ Y₁ Y₂ : Type*} (F : Set (X₁ → Y₁)) (G : Set (X₂ → Y₂)) :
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

/-- The pinned subclass `H_{w → c}`. -/
def pin {X Y : Type*} (H : Set (X → Y)) (w : X) (c : Y) : Set (X → Y) :=
  {h | h ∈ H ∧ h w = c}

/-- `C₂`: all functions from two points to two labels. -/
def cube2 : Set (Fin 2 → Fin 2) := Set.univ

/-- Proposition 5.1 with `k = k' = 1`: `C₂` DS-shatters two points, but `C₂ ⊗ C₂` DS-shatters no
set of three or more points. So `DS(C₂ ⊗ C₂) ≤ 2 < DS(C₂) + DS(C₂) - 1`. -/
def CornerStatement : Prop :=
  (∃ S : Finset (Fin 2), S.card = 2 ∧ DSShatters cube2 S) ∧
    ∀ S : Finset (Fin 2 × Fin 2), DSShatters (prod cube2 cube2) S → S.card ≤ 2

/-- `F = {0,1}³ ∖ {011, 100}` of Example 5.5. -/
def exF : Set (Fin 3 → Fin 2) := {f | f ≠ ![0, 1, 1] ∧ f ≠ ![1, 0, 0]}

/-- `G = {0,1}³ ∖ {001, 110}` of Example 5.5. -/
def exG : Set (Fin 3 → Fin 2) := {g | g ≠ ![0, 0, 1] ∧ g ≠ ![1, 1, 0]}

/-- Example 5.5: `F ⊗ G` DS-shatters the diagonal, `F` and `G` DS-shatter no three points, and no
pinned subclass of `F` or `G` DS-shatters two points. -/
def DiagonalStatement : Prop :=
  DSShatters (prod exF exG) {(0, 0), (1, 1), (2, 2)} ∧
    (∀ S, DSShatters exF S → S.card ≤ 2) ∧ (∀ S, DSShatters exG S → S.card ≤ 2) ∧
    (∀ w c S, DSShatters (pin exF w c) S → S.card ≤ 1) ∧
    (∀ w c S, DSShatters (pin exG w c) S → S.card ≤ 1)

/-- A family of sets shatters `T` if it cuts out every subset of `T`. -/
def Shatters {X : Type*} [DecidableEq X] (A : Finset (Finset X)) (T : Finset X) : Prop :=
  ∀ t ⊆ T, ∃ a ∈ A, a ∩ T = t

/-- The pairwise intersections `{a ∩ b : a ∈ A, b ∈ B}`. -/
def meet {X : Type*} [DecidableEq X] (A B : Finset (Finset X)) : Finset (Finset X) :=
  (A ×ˢ B).image fun p => p.1 ∩ p.2

/-- `𝒜 = {123, 12, 13, 2}` of Example 6.4, with the points `1, 2, 3` written `0, 1, 2`. -/
def exA : Finset (Finset (Fin 3)) := {{0, 1, 2}, {0, 1}, {0, 2}, {1}}

/-- `ℬ = {123, 23, 13}` of Example 6.4. -/
def exB : Finset (Finset (Fin 3)) := {{0, 1, 2}, {1, 2}, {0, 2}}

/-- Example 6.4: `𝒜` and `ℬ` shatter no two points, and `𝒜 ⊓ ℬ` shatters all three points. -/
def MeetStatement : Prop :=
  (∀ T, Shatters exA T → T.card ≤ 1) ∧ (∀ T, Shatters exB T → T.card ≤ 1) ∧
    Shatters (meet exA exB) Finset.univ

/-- The lower bound for the DS dimension of a product: for `0 < h` and `k < h (φ - h)` there are
finite classes `F` and `G` that DS-shatter no set of more than `k + φ - 1` and `k + φ - 1 + e`
points, whose product DS-shatters `3 k + e` points. -/
def DSLowerStatement : Prop :=
  ∀ h k φ e : ℕ, 0 < h → k < h * (φ - h) →
    ∃ (X₁ X₂ Y : Type) (_ : Fintype X₁) (_ : Fintype X₂) (_ : Fintype Y) (F : Set (X₁ → Y))
      (G : Set (X₂ → Y)), (∀ S, DSShatters F S → S.card ≤ k + φ - 1) ∧
        (∀ S, DSShatters G S → S.card ≤ k + φ - 1 + e) ∧
        ∃ S : Finset (X₁ × X₂), S.card = 3 * k + e ∧ DSShatters (prod F G) S

end DirectSumDims
