import GroupSequencing.BinaryFiveGroupStatement
import GroupSequencing.Certificates.BinaryFive

/-!
# The group `𝔽₂⁵` is strongly sequenceable

The certificate of `Certificates.BinaryFive` passes `Cert.check`, so every set of
nonzero vectors of `𝔽₂⁵` is sequenceable.
-/

namespace BinaryFive

theorem binaryFiveGroup : BinaryFiveGroupStatement :=
  Check.sequenceable_of_check Check.cert_check

#print axioms binaryFiveGroup

end BinaryFive
