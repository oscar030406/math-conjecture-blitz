import GroupSequencing.BinaryIntervalBoundStatement

namespace GroupSequencing.BinaryIntervalBound

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem binaryIntervalBound : BinaryIntervalBoundStatement := by
  unfold BinaryIntervalBoundStatement
  decide

#print axioms binaryIntervalBound

end GroupSequencing.BinaryIntervalBound
