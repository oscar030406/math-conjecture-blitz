import DirectSumDims.Statements
import Mathlib.Data.Fintype.Powerset

/-!
# Example 6.4

Two set systems on three points with VC dimension 1 whose pairwise intersections shatter all
three points. Every claim is a finite check.
-/

namespace DirectSumDims

instance (A : Finset (Finset (Fin 3))) (T : Finset (Fin 3)) : Decidable (Shatters A T) := by
  unfold Shatters
  infer_instance

theorem meetTheorem : MeetStatement := by
  unfold MeetStatement
  decide

end DirectSumDims
