import StackLayouts
import StackSlotLabels

namespace StackSlots

/-- An edge is marked exactly when its child starts a new block. -/
inductive MarkedBranch where
  | empty
  | node (cut : Bool) (l r : MarkedBranch)

def rootCut : MarkedBranch → Bool
  | .empty => true
  | .node cut _ _ => cut

/-- A nonempty tree starts its first block at the root. The root bit is
implicit when writing the marks, since there is no incoming edge. -/
abbrev MarkedSlots := {m : MarkedBranch // rootCut m = true}

def MarkedSlots.empty : MarkedSlots := ⟨.empty, rfl⟩

end StackSlots

/-! A marked low tree and its empty-slot mask carry exactly the same information
as a plain binary tree with nonnegative counts on its external leaves. -/
namespace StackMarkedShape

open StackSlots (MarkedBranch MarkedSlots rootCut)
open StackDecorations (Low lowCount marks)
open StackLayouts (PackedGroup packedWidth packedSize)

def branchShape : MarkedBranch → Low Unit
  | .empty => .tip ()
  | .node _ l r => .fork (branchShape l) (branchShape r)

def branchBits : MarkedBranch → List Bool
  | .empty => []
  | .node b l r => b :: (branchBits l ++ branchBits r)

def shape (m : MarkedSlots) := branchShape m.val
def bits (m : MarkedSlots) := (branchBits m.val).tail
def nodes (m : MarkedSlots) := lowCount (shape m)
def blocks (m : MarkedSlots) := (branchBits m.val).count true

abbrev Marked (k l : Nat) :=
  {p : List Bool × MarkedSlots // p.1.length = k ∧ nodes p.2 = l ∧ p.1.count false = blocks p.2}

def restoreBranch : Low Unit → List Bool → MarkedBranch
  | .tip _, _ => .empty
  | .fork l r, bs => .node (bs.headD false)
      (restoreBranch l (bs.tail.take (lowCount l)))
      (restoreBranch r (bs.tail.drop (lowCount l)))

def restore (t : Low Unit) (bs : List Bool) : MarkedSlots :=
  ⟨restoreBranch t (true :: bs), by cases t <;> rfl⟩

lemma length_branch (b : MarkedBranch) : (branchBits b).length = lowCount (branchShape b) := by
  induction b <;> simp [branchBits, branchShape, lowCount, *]

lemma restore_branch (b : MarkedBranch) : restoreBranch (branchShape b) (branchBits b) = b := by
  induction b with
  | empty => rfl
  | node bit l r il ir => simp [restoreBranch, branchShape, branchBits, ← length_branch l, il, ir]

lemma branch_shape (t : Low Unit) (bs : List Bool) : branchShape (restoreBranch t bs) = t := by
  induction t generalizing bs <;> simp [branchShape, restoreBranch, *]

lemma branch_bits (t : Low Unit) (bs : List Bool) (h : bs.length = lowCount t) :
    branchBits (restoreBranch t bs) = bs := by
  induction t generalizing bs with
  | tip => simp_all [lowCount, restoreBranch, branchBits]
  | fork l r il ir =>
    cases bs with
    | nil => simp [lowCount] at h
    | cons b bs =>
      simp only [List.length_cons, lowCount, Nat.add_right_cancel_iff] at h
      simp only [restoreBranch, List.headD_cons, List.tail_cons, branchBits]
      rw [il _ (by simp [h]), ir _ (by simp [h]), List.take_append_drop]

lemma restore_bits (m : MarkedSlots) : restore (shape m) (bits m) = m := by
  obtain ⟨m, cut⟩ := m
  apply Subtype.ext
  cases m with
  | empty => rfl
  | node b l r =>
    change b = true at cut
    subst b
    exact restore_branch (.node true l r)

lemma shape_restore (t : Low Unit) (bs : List Bool) : shape (restore t bs) = t :=
  branch_shape t (true :: bs)

lemma bits_restore (l r : Low Unit) (bs : List Bool)
    (h : bs.length = lowCount l + lowCount r) :
    bits (restore (.fork l r) bs) = bs :=
  congrArg List.tail (branch_bits (.fork l r) (true :: bs) (by simp [h, lowCount]))

def plain : Low Nat → Low Unit
  | .tip _ => .tip ()
  | .fork l r => .fork (plain l) (plain r)

def counts : Low Nat → List Nat
  | .tip k => [k]
  | .fork l r => counts l ++ counts r

def paint : Low Unit → List Nat → Low Nat
  | .tip _, ks => .tip (ks.headD 0)
  | .fork l r, ks => .fork (paint l (ks.take (lowCount l + 1)))
      (paint r (ks.drop (lowCount l + 1)))

lemma counts_length (t : Low Nat) : (counts t).length = lowCount (plain t) + 1 := by
  induction t <;> simp_all [counts, plain, lowCount]
  omega

lemma counts_sum (t : Low Nat) : (counts t).sum = marks t := by
  induction t <;> simp_all [counts, marks]

lemma plain_count (t : Low Nat) : lowCount (plain t) = lowCount t := by
  induction t <;> simp_all [plain, lowCount]

lemma paint_counts (t : Low Nat) : paint (plain t) (counts t) = t := by
  induction t with
  | tip => rfl
  | fork l r il ir => simp [plain, counts, paint, ← counts_length l, il, ir]

lemma plain_paint (t : Low Unit) (ks : List Nat) : plain (paint t ks) = t := by
  induction t generalizing ks <;> simp [paint, plain, *]

lemma counts_paint (t : Low Unit) (ks : List Nat) (h : ks.length = lowCount t + 1) :
    counts (paint t ks) = ks := by
  induction t generalizing ks with
  | tip =>
    obtain ⟨k,rfl⟩ := List.length_eq_one_iff.mp h
    rfl
  | fork l r il ir =>
    simp only [lowCount] at h
    simp only [paint, counts]
    rw [il _ (by simp [h]; omega), ir _ (by simp [h]; omega), List.take_append_drop]

lemma bool_counts (xs : List Bool) : xs.count false + xs.count true = xs.length := by
  induction xs with
  | nil => rfl
  | cons b xs ih => cases b <;> simp_all <;> omega

lemma only_stars (xs : List Bool) (h : xs.count false = 0) :
    xs = List.replicate xs.length true := by
  induction xs with
  | nil => rfl
  | cons b xs ih =>
    cases b with
    | false => simp at h
    | true =>
      have hs : xs.count false = 0 := by simpa using h
      exact congrArg (List.cons true) (ih hs)

lemma replicate_stars (n : Nat) : (List.replicate n true).count false = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [List.replicate_succ] using ih

lemma bits_nodes (m : MarkedSlots) (h : 0 < nodes m) :
    (bits m).length + 1 = nodes m ∧ blocks m = (bits m).count true + 1 := by
  obtain ⟨m, cut⟩ := m
  cases m with
  | empty => simp [nodes, shape, branchShape, lowCount] at h
  | node b l r =>
    change b = true at cut
    subst b
    simp [bits, nodes, blocks, shape, branchShape, branchBits, lowCount, length_branch]

lemma bits_restore_pos (t : Low Unit) (bs : List Bool) (h : bs.length + 1 = lowCount t) :
    bits (restore t bs) = bs := by
  cases t with
  | tip => simp [lowCount] at h
  | fork l r => exact bits_restore l r bs (Nat.add_right_cancel h)

abbrev ShapeOf (l : Nat) := {t : Low Unit // lowCount t = l}

def markWords (s e : Nat) :
    Marked (s+1) (e+1) ≃ ShapeOf (e+1) × StackSlotLabels.SlotEdgeMarks e s where
  toFun := fun ⟨⟨mask, m⟩, hk, hn, hb⟩ => by
    change mask.length = s+1 at hk
    change nodes m = e+1 at hn
    change mask.count false = blocks m at hb
    obtain ⟨he, hc⟩ := bits_nodes m (by omega)
    have htotal := bool_counts mask
    exact (⟨shape m, hn⟩, ⟨(mask, bits m), hk, by change (bits m).length = e; omega,
      by change mask.count true + (bits m).count true = s; omega⟩)
  invFun := fun ⟨⟨t, ht⟩, ⟨⟨mask, edges⟩, hmask, he, hs⟩⟩ => by
    change mask.length = s+1 at hmask
    change edges.length = e at he
    change mask.count true + edges.count true = s at hs
    have hn : nodes (restore t edges) = e+1 := by simp [nodes, shape_restore, ht]
    have hbits := bits_restore_pos t edges (by omega)
    have hblock := (bits_nodes (restore t edges) (by omega)).2
    have htotal := bool_counts mask
    rw [hbits] at hblock
    exact ⟨(mask, restore t edges), hmask, hn, by change mask.count false = blocks (restore t edges); omega⟩
  left_inv := by
    rintro ⟨⟨mask, m⟩, hk, hn, hb⟩
    exact Subtype.ext (congrArg (Prod.mk mask) (restore_bits m))
  right_inv := by
    rintro ⟨⟨t, ht⟩, ⟨⟨mask, edges⟩, hmask, he, hs⟩⟩
    change edges.length = e at he
    exact Prod.ext (Subtype.ext (shape_restore t edges))
      (Subtype.ext (congrArg (Prod.mk mask) (bits_restore_pos t edges (by omega))))

lemma cons_counts (t : Low Nat) : (counts t).headD 0 :: (counts t).tail = counts t := by
  have h := counts_length t
  cases e : counts t with
  | nil => simp [e] at h
  | cons => rfl

def leafWords (s e : Nat) :
    PackedGroup (s+1) (e+1) ≃ ShapeOf (e+1) × StackSlotLabels.LeafCounts e s where
  toFun
    | ⟨none,hk,_⟩ => False.elim (by simp [packedWidth] at hk)
    | ⟨some t,hk,hn⟩ => by
      have hl := counts_length t
      have hm := counts_sum t
      change lowCount t = e+1 at hn
      change marks t + 1 = s+1 at hk
      have hc := cons_counts t
      rw [← hc] at hl hm
      simp only [List.length_cons, List.sum_cons, plain_count, hn] at hl hm
      exact (⟨plain t, (plain_count t).trans hn⟩,
        ⟨((counts t).headD 0, (counts t).tail), by change (counts t).tail.length = e+1; omega,
          by change (counts t).headD 0 + (counts t).tail.sum = s; omega⟩)
  invFun := fun ⟨⟨t, ht⟩, ⟨⟨first, rest⟩, hr, hs⟩⟩ => by
    have hc := counts_paint t (first :: rest) (by simp [hr, ht])
    have hm := counts_sum (paint t (first :: rest))
    rw [hc, List.sum_cons, hs] at hm
    exact ⟨some (paint t (first :: rest)), by simp [packedWidth, ← hm],
      by simp [packedSize, ← plain_count (paint t _), plain_paint, ht]⟩
  left_inv := by
    rintro ⟨_ | t, hk, hn⟩
    · simp [packedWidth] at hk
    · apply Subtype.ext
      change some (paint (plain t) ((counts t).headD 0 :: (counts t).tail)) = some t
      rw [cons_counts, paint_counts]
  right_inv := by
    rintro ⟨⟨t, ht⟩, ⟨⟨first, rest⟩, hr, hs⟩⟩
    apply Prod.ext
    · exact Subtype.ext (plain_paint t _)
    · apply Subtype.ext
      change ((counts (paint t (first :: rest))).headD 0, (counts (paint t (first :: rest))).tail) = _
      rw [counts_paint t _ (by simp [hr, ht])]
      rfl

private lemma marked_none {k : Nat} (v : Marked k 0) :
    v.val = (List.replicate k true, MarkedSlots.empty) := by
  obtain ⟨⟨xs, ⟨m, cut⟩⟩, hk, hn, hb⟩ := v
  cases m with
  | empty =>
    change xs.count false = 0 at hb
    exact congrArg (fun ys => (ys, MarkedSlots.empty)) ((only_stars xs hb).trans (hk ▸ rfl))
  | node b l r => simp [nodes, shape, branchShape, lowCount] at hn

private lemma marked0 {l : Nat} (v : Marked 0 l) : v.val = ([], MarkedSlots.empty) := by
  obtain ⟨⟨xs, ⟨m, cut⟩⟩, hk, _, hb⟩ := v
  obtain rfl : xs = [] := List.length_eq_zero_iff.mp hk
  cases m with
  | empty => rfl
  | node b l r =>
    change b = true at cut
    subst b
    simp [blocks, branchBits] at hb

private lemma packed0 {l : Nat} (v : PackedGroup 0 l) : v.val = none := by
  obtain ⟨_ | t, h, _⟩ := v
  · rfl
  · simp [packedWidth] at h

/-- Transfer all marked internal edges and empty slots to low-tree leaf counts. -/
def markedEquiv (k l : Nat) : Marked k l ≃ PackedGroup k l := by
  cases k with
  | zero =>
    refine ⟨fun x => ⟨none, rfl, ?_⟩, fun x => ⟨([], MarkedSlots.empty), rfl, ?_, rfl⟩,
      fun x => Subtype.ext (marked0 x).symm, fun x => Subtype.ext (packed0 x).symm⟩
    · have h := x.property.2.1
      rw [marked0 x] at h
      exact h
    · have h := x.property.2
      rw [packed0 x] at h
      exact h
  | succ s =>
    cases l with
    | zero =>
      refine ⟨fun _ => ⟨some (.tip s), rfl, rfl⟩,
        fun _ =>
          ⟨(List.replicate (s+1) true, MarkedSlots.empty), by simp, rfl, replicate_stars _⟩,
        fun x => Subtype.ext (marked_none x).symm, ?_⟩
      rintro ⟨_ | (_ | ⟨l,r⟩), hk, hn⟩
      · simp [packedWidth] at hk
      · apply Subtype.ext
        simp only [packedWidth, marks, Nat.add_right_cancel_iff] at hk
        simp [hk]
      · simp [packedSize, lowCount] at hn
    | succ e =>
      exact (markWords s e).trans (((Equiv.refl _).prodCongr
        (StackSlotLabels.marksEquivLeafCounts e s)).trans (leafWords s e).symm)

end StackMarkedShape
