import Mathlib.Algebra.Group.Basic

namespace GroupSequencing

/-- The change in one subset sum when two values move from the common
membership type to the two pivot types. -/
def subsetPivotRow {G : Type*} [AddCommGroup G]
    (base first second : Bool) (x y : G) : G :=
  ((if first then x else 0) - (if base then x else 0)) +
    ((if second then y else 0) - (if base then y else 0))

/-- Two labelled subset sums determine both pivot values whenever the
three membership types are distinct corners of the Boolean square. -/
def TwoSubsetStatement : Prop :=
  ∀ {G : Type} [AddCommGroup G] (base first second : Bool × Bool),
    base ≠ first → base ≠ second → first ≠ second →
    Function.Injective (fun values : G × G =>
      (subsetPivotRow base.1 first.1 second.1 values.1 values.2,
       subsetPivotRow base.2 first.2 second.2 values.1 values.2))

end GroupSequencing
