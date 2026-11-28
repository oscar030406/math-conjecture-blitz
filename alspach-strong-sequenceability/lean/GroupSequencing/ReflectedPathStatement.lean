import Mathlib.Data.List.Nodup
import Mathlib.Data.ZMod.Basic

namespace GroupSequencing

/-- Vertices starting at zero and using the given decreasing lengths with alternating signs. -/
def alternatingVertices : List ℕ → List ℕ
  | [] => [0]
  | a :: ds => 0 :: (alternatingVertices ds).map (a - ·)

/-- The two reflected paths visit distinct residues, including both ends of the connecting edge. -/
def ReflectedPathStatement : Prop :=
  ∀ (n bridge : ℕ) (ds : List ℕ), 0 < bridge → 2 * bridge ≤ n →
    ds.Pairwise (· > ·) → (∀ d ∈ ds, 0 < d ∧ d < bridge) →
    let vertices := alternatingVertices ds
    ((vertices ++ vertices.reverse.map (bridge + ·)).map (fun x : ℕ => (x : ZMod n))).Nodup

end GroupSequencing
