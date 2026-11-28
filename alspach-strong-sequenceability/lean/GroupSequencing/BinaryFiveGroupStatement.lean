import GroupSequencing.BinaryFiveStatement
import Mathlib.Data.ZMod.Defs

namespace BinaryFive

/-- Theorem A for `𝔽₂⁵`: every set of nonzero vectors of `(ZMod 2)⁵` is sequenceable,
so the group `𝔽₂⁵` is strongly sequenceable. -/
def BinaryFiveGroupStatement : Prop :=
  ∀ A : Finset (Fin 5 → ZMod 2), 0 ∉ A → Sequenceable A

end BinaryFive
