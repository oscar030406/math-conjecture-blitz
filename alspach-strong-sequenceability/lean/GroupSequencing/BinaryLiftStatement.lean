import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Finset.Card

namespace GroupSequencing.BinaryLift

/-- Endpoints of a step of color `v` from `u`. -/
def edge {G : Type*} [AddCommGroup G] [DecidableEq G] (u v : G) : Finset G :=
  {u, u + v}

/-- With occupied vertices `U` and forbidden targets `T`, a new base exists
whenever more than `2 * |U| + |T|` bases are available. -/
def FreshEdgeStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] [DecidableEq G] (W U T : Finset G) (v : G),
    2 * U.card + T.card < W.card →
    ∃ u ∈ W, u ∉ U ∧ u + v ∉ U ∧ u + v ∉ T

/-- Choose one edge for each nonzero color, with disjoint endpoint sets.
Taking `T = {0}` avoids zero as a target. -/
def DisjointEdgesStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] [DecidableEq G] (W T colors : Finset G),
    (∀ v ∈ colors, v ≠ 0) → 4 * (colors.card - 1) + T.card < W.card →
    ∃ base : G → G,
      (∀ v ∈ colors, base v ∈ W ∧ base v + v ∉ T ∧ base v ≠ base v + v) ∧
      ∀ v ∈ colors, ∀ w ∈ colors, v ≠ w →
        Disjoint (edge (base v) v) (edge (base w) w)

/-- Inserting the two terms `x,x+d` in either order ends at `z+d` if
`x+x=0`. Choose the order to avoid one point at the intermediate step. -/
def FiberPairStatement : Prop :=
  ∀ {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (π : G →+ Q)
    (z x d avoid : G), x + x = 0 → d ≠ 0 → π d = 0 →
    ∃ a b : G,
      ((a = x ∧ b = x + d) ∨ (a = x + d ∧ b = x)) ∧
      z + a ≠ avoid ∧ π (z + a) = π z + π x ∧ (z + a) + b = z + d

end GroupSequencing.BinaryLift
