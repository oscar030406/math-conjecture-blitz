import StackStatement
import Mathlib.Tactic.Ring
import Mathlib.RingTheory.PowerSeries.NoZeroDivisors

namespace CyclicStack

def AllTriples (p : ℕ → ℕ → ℕ → Prop) : List ℕ → Prop
  | [] => True
  | a :: L => L.Pairwise (p a) ∧ AllTriples p L

theorem allTriples_iff (a : ℕ) (L : List ℕ) :
    AllTriples Cyc (a :: L) ↔ L.Pairwise (Cyc a) := by
  constructor
  · exact And.left
  · intro h
    refine ⟨h, ?_⟩
    induction L with
    | nil => trivial
    | cons b L ih =>
      obtain ⟨hb, ht⟩ := List.pairwise_cons.mp h
      refine ⟨ht.imp_of_mem ?_, ih ht⟩
      intro x y hx hy hxy
      have hbx := hb x hx
      have hby := hb y hy
      unfold Cyc at hbx hby hxy ⊢
      omega

theorem reverse_iff (x y z : ℕ) (hxy : x ≠ y) (hyz : y ≠ z) (hxz : x ≠ z) :
    ¬ Cyc z y x ↔ Cyc x y z := by
  unfold Cyc
  omega

open PowerSeries

theorem series_reduction (G : PowerSeries ℤ)
    (h : G = 1 + (2 * X - X^2) * G^2 - X^2 * G^3) :
    G = 1 + X * G + X * G^2 := by
  have hn : (1 - X * G : PowerSeries ℤ) ≠ 0 := by
    intro hzero
    have hc := congrArg (constantCoeff (R := ℤ)) hzero
    simp at hc
  have hf : (G - (1 + X * G + X * G^2)) * (1 - X * G) = 0 := by
    calc
      _ = G - (1 + (2 * X - X^2) * G^2 - X^2 * G^3) := by ring
      _ = 0 := sub_eq_zero.mpr h
  exact sub_eq_zero.mp ((mul_eq_zero.mp hf).resolve_right hn)

#print axioms allTriples_iff
#print axioms reverse_iff
#print axioms series_reduction

end CyclicStack
