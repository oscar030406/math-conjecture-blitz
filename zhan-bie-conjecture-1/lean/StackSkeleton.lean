import Mathlib.Algebra.BigOperators.Group.List.Basic
import StackDecorations
import StackSlotLabels

/-! The binary tree records every empty child; a plane tree is represented by its
ordered list of root children.  The constructor `snoc s c` appends child `c`
to the list `s`.  Consequently both the empty binary skeleton and the
one-vertex plane tree are explicit objects. -/

namespace StackSkeleton

open StackDecorations (Low lowCount)
open StackSlotLabels (runs symbols symbols_runs runs_replicate)

inductive Plane where
  | leaf
  | snoc (earlierChildren lastChild : Plane)

/-- The postorder word records slots as true and high nodes as false. -/
def post : Low Unit → List Bool
  | .tip _ => [true]
  | .fork l r => post l ++ post r ++ [false]

def degree : Plane → Nat
  | .leaf => 0
  | .snoc s _ => degree s + 1

def nonrootCount : Plane → Nat
  | .leaf => 0
  | .snoc s c => nonrootCount s + nonrootCount c + 1

/-- Preorder degrees of the root's ordered forest of children. -/
def childDegrees : Plane → List Nat
  | .leaf => []
  | .snoc s c => childDegrees s ++ (degree c :: childDegrees c)

def degrees (p : Plane) : List Nat := degree p :: childDegrees p

def bump : List Nat → List Nat
  | [] => [1]
  | k :: ks => (k + 1) :: ks

/-- Read the slot runs, retaining the trailing run even when its length is zero. -/
def gaps (w : List Bool) : List Nat := (runs w).1 :: (runs w).2

lemma gaps_slot (w : List Bool) : gaps (true :: w) = bump (gaps w) := rfl

lemma gaps_high (w : List Bool) : gaps (false :: w) = 0 :: gaps w := rfl

lemma gaps_injective : Function.Injective gaps := by
  intro x y h
  obtain ⟨hf, ht⟩ := List.cons.inj h
  exact (symbols_runs x).symm.trans ((congrArg₂ symbols hf ht).trans (symbols_runs y))

/-- Replace the rightmost leaf of a plane tree by another plane tree. -/
def graft : Plane → Plane → Plane
  | .leaf, q => q
  | .snoc s c, q => .snoc s (graft c q)

/-- Glue at the last leaf, giving the right operand one additional final leaf. -/
def toPlane : Low Unit → Plane
  | .tip _ => .leaf
  | .fork l r => graft (toPlane l) (.snoc (toPlane r) .leaf)

def unroll : Plane → Low Unit → Low Unit
  | .leaf, acc => acc
  | .snoc s c, acc => unroll c (.fork acc (unroll s (.tip ())))

def toBinary (p : Plane) : Low Unit := unroll p (.tip ())

lemma graft_leaf (p : Plane) : graft p .leaf = p := by
  induction p with
  | leaf => rfl
  | snoc s c _ ih => simp [graft, ih]

lemma graft_assoc (a b c : Plane) : graft (graft a b) c = graft a (graft b c) := by
  induction a with
  | leaf => rfl
  | snoc s t _ ih => simp [graft, ih]

lemma unroll_graft (p q : Plane) (a : Low Unit) :
    unroll (graft p q) a = unroll q (unroll p a) := by
  induction p generalizing a with
  | leaf => rfl
  | snoc s c _ ih => simp [graft, unroll, ih]

theorem toBinary_toPlane (t : Low Unit) : toBinary (toPlane t) = t := by
  unfold toBinary
  induction t with
  | tip => rfl
  | fork l r hl hr => simp [toPlane, unroll_graft, unroll, hl, hr]

lemma image_unroll (p : Plane) (a : Low Unit) :
    toPlane (unroll p a) = graft (toPlane a) p := by
  induction p generalizing a with
  | leaf => simp [unroll, graft_leaf]
  | snoc s c hs hc => simp [unroll, hc, toPlane, hs, graft_assoc, graft]

lemma graft_size (p q : Plane) :
    nonrootCount (graft p q) = nonrootCount p + nonrootCount q := by
  induction p with
  | leaf => simp [graft, nonrootCount]
  | snoc s c _ ih => simp [graft, nonrootCount, ih]; omega

/-- Write each preorder degree in unary, then write a high marker. -/
def emit : List Nat → List Bool
  | [] => []
  | k :: ks => List.replicate k true ++ false :: emit ks

/-- The degree word with its final high marker omitted. -/
def prefixWord : Plane → List Bool
  | .leaf => []
  | .snoc s c => (true :: emit (degrees s)) ++ prefixWord c

lemma emit_append (a b : List Nat) : emit (a ++ b) = emit a ++ emit b := by
  induction a with
  | nil => rfl
  | cons k ks ih => simp [emit, ih, List.append_assoc]

lemma prefix_close (p : Plane) : prefixWord p ++ [false] = emit (degrees p) := by
  induction p with
  | leaf => rfl
  | snoc s c _ hc =>
    simp [prefixWord, List.append_assoc, hc, degrees, degree, childDegrees, emit,
      List.replicate_succ, emit_append]

lemma prefix_graft (p q : Plane) :
    prefixWord (graft p q) = prefixWord p ++ prefixWord q := by
  induction p with
  | leaf => rfl
  | snoc s c _ ih => simp [graft, prefixWord, ih, List.append_assoc]

lemma post_eq (t : Low Unit) : post t = true :: prefixWord (toPlane t) := by
  induction t with
  | tip => rfl
  | fork l r hl hr =>
    simp [post, toPlane, hl, hr, prefix_graft, prefixWord, List.append_assoc, prefix_close]

lemma gaps_nonempty (w : List Bool) : gaps w ≠ [] := by simp [gaps]

lemma gaps_close (w : List Bool) : gaps (w ++ [false]) = gaps w ++ [0] := by
  induction w with
  | nil => rfl
  | cons t w ih =>
    cases t with
    | false => simp [gaps_high, ih]
    | true => rw [List.cons_append, gaps_slot, ih, gaps_slot]; rfl

lemma gaps_run (n : Nat) (w : List Bool) :
    gaps (List.replicate n true ++ false :: w) = n :: gaps w := by
  simp [gaps, runs_replicate, runs]

lemma gaps_emit (ks : List Nat) : gaps (emit ks) = ks ++ [0] := by
  induction ks with
  | nil => rfl
  | cons k ks ih => simp [emit, gaps_run, ih]

lemma gaps_prefix (p : Plane) : gaps (prefixWord p) = degrees p := by
  have h := congrArg gaps (prefix_close p)
  simpa [gaps_close, gaps_emit] using h

/-- Recover the plane tree with its ordered children. -/
theorem toPlane_toBinary (p : Plane) : toPlane (toBinary p) = p := image_unroll p (.tip ())

/-- Every high node contributes exactly one nonroot plane vertex. -/
theorem skeleton_size (t : Low Unit) : nonrootCount (toPlane t) = lowCount t := by
  induction t with
  | tip => rfl
  | fork l r hl hr => simp [toPlane, graft_size, nonrootCount, lowCount, hl, hr, Nat.add_assoc]

/-- The initial gap gets the root shift; every later gap is its preorder degree.
For a nonempty skeleton the final gap is the zero of the appended last leaf. -/
theorem skeleton_degrees (t : Low Unit) :
    gaps (post t) = bump (degrees (toPlane t)) := by
  rw [post_eq, gaps_slot, gaps_prefix]

end StackSkeleton
