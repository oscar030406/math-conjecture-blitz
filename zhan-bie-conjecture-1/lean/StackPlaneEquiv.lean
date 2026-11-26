import StackLayouts
import StackSchroeder

/-! Read the preorder fields into the Schröder code. A nonroot vertex of positive
degree supplies one first child and distributes its other children at low leaves. -/
namespace StackPlaneEquiv

open StackSkeleton StackDecorations StackLayouts CyclicStack.Schroeder

private def makeBud : Field → List Bud → Bud
  | some t, b :: bs => .more b (fill t bs)
  | _, _ => .stop

/-- Read the earlier siblings, then the last child's field and descendants. -/
private def readForest : Plane → List Field → List Bud
  | .leaf, _ => []
  | .snoc s c, xs =>
    let n := (childDegrees s).length
    let tail := xs.drop n
    readForest s (xs.take n) ++ [makeBud (tail.headD none) (readForest c tail.tail)]

private lemma read_snoc (s c : Plane) (xs : List Field) (o : Field) (ys : List Field)
    (hn : (childDegrees s).length = xs.length) :
    readForest (.snoc s c) (xs ++ o :: ys) =
      readForest s xs ++ [makeBud o (readForest c ys)] := by
  simp [readForest, hn]

private structure Entry where
  plane : Plane
  label : Field
  below : List Field

private def planes (es : List Entry) (p : Plane) : Plane :=
  es.foldl (fun p e => .snoc p e.plane) p

private def fields (es : List Entry) : List Field := es.flatMap fun e => e.label :: e.below

mutual
  private def describe : Bud → Entry
    | .stop => ⟨.leaf, none, []⟩
    | .more b g =>
      let es := describe b :: describeCode g
      ⟨planes es .leaf, some (outline g), fields es⟩
  private def describeCode : Code → List Entry
    | .tip bs => describeList bs
    | .fork l r => describeCode l ++ describeCode r
  private def describeList : List Bud → List Entry
    | [] => []
    | b :: bs => describe b :: describeList bs
end

private lemma describeList_append (bs cs : List Bud) :
    describeList (bs ++ cs) = describeList bs ++ describeList cs := by
  induction bs <;> simp_all [describeList]

private lemma describe_entries (g : Code) : describeList (entries g) = describeCode g := by
  induction g <;> simp_all [entries, describeCode, describeList_append]

private lemma childWeight_append (bs cs : List Bud) :
    childWeight (bs ++ cs) = childWeight bs + childWeight cs := by
  induction bs <;> simp_all [childWeight, Nat.add_assoc]

private lemma code_weight (g : Code) :
    Code.weight g = lowCount (outline g) + childWeight (entries g) := by
  induction g with
  | tip => simp [Code.weight, outline, lowCount, entries]
  | fork l r il ir =>
    simp only [Code.weight, outline, lowCount, entries, childWeight_append, il, ir]
    omega

private def fieldWeight (xs : List Field) : ℕ := (xs.map packedSize).sum

private lemma fieldWeight_append (xs ys : List Field) :
    fieldWeight (xs ++ ys) = fieldWeight xs + fieldWeight ys := by
  simp [fieldWeight]

private def describes (e : Entry) (b : Bud) : Prop :=
  packedWidth e.label = degree e.plane ∧ e.below.map packedWidth = childDegrees e.plane ∧
  makeBud e.label (readForest e.plane e.below) = b ∧
  nonrootCount e.plane + 1 + fieldWeight (e.label :: e.below) = b.weight

private lemma forest_spec {es : List Entry} {bs : List Bud} (h : List.Forall₂ describes es bs)
    (p : Plane) (xs : List Field) (hw : xs.map packedWidth = childDegrees p) :
    (xs ++ fields es).map packedWidth = childDegrees (planes es p) ∧
    degree (planes es p) = degree p + bs.length ∧
    readForest (planes es p) (xs ++ fields es) = readForest p xs ++ bs ∧
    nonrootCount (planes es p) + fieldWeight (fields es) =
      nonrootCount p + childWeight bs := by
  induction h generalizing p xs with
  | nil => simpa [planes, fields, fieldWeight, childWeight] using hw
  | @cons e b es bs he _ ih =>
    obtain ⟨he, hb, hr, hz⟩ := he
    have len : (childDegrees p).length = xs.length := by simp [← hw]
    have next : (xs ++ e.label :: e.below).map packedWidth = childDegrees (.snoc p e.plane) := by
      simp [hw, he, hb, childDegrees]
    obtain ⟨fw, fd, fr, fz⟩ := ih (.snoc p e.plane) (xs ++ e.label :: e.below) next
    rw [read_snoc _ _ _ _ _ len, hr] at fr
    have cat : fields (e :: es) = (e.label :: e.below) ++ fields es := rfl
    have pl : planes (e :: es) p = planes es (.snoc p e.plane) := rfl
    refine ⟨by simpa only [cat, pl, List.append_assoc] using fw, ?_,
      by simpa only [cat, pl, List.append_assoc, List.singleton_append] using fr, ?_⟩
    · simp [pl, fd, degree, Nat.add_right_comm, Nat.add_assoc]
    · simp only [cat, pl, fieldWeight_append, childWeight]
      simp only [nonrootCount] at fz
      omega

private lemma append_rel {es et : List Entry} {bs bt : List Bud}
    (h : List.Forall₂ describes es bs) (h' : List.Forall₂ describes et bt) :
    List.Forall₂ describes (es ++ et) (bs ++ bt) := by
  induction h with
  | nil => exact h'
  | cons he _ ih => exact .cons he ih

mutual
  private theorem bud_spec : ∀ b : Bud, describes (describe b) b
    | .stop => ⟨rfl, rfl, rfl, rfl⟩
    | .more b g => by
      have rel := List.Forall₂.cons (bud_spec b) (code_spec g)
      obtain ⟨hw, hd, hr, hz⟩ := forest_spec rel .leaf [] rfl
      simp only [degree, nonrootCount, List.nil_append, readForest, Nat.zero_add] at hw hd hr hz
      refine ⟨?_, hw, ?_, ?_⟩
      · simpa [describe, packedWidth, entries_length] using hd.symm
      · simp only [describe, hr, makeBud, fill_read]
      · simp only [describe, Bud.weight, code_weight, fieldWeight, List.map_cons,
          List.sum_cons, packedSize]
        simp only [childWeight, fieldWeight] at hz
        omega
  private theorem code_spec : ∀ g : Code, List.Forall₂ describes (describeCode g) (entries g)
    | .tip bs => list_spec bs
    | .fork l r => append_rel (code_spec l) (code_spec r)
  private theorem list_spec : ∀ bs : List Bud, List.Forall₂ describes (describeList bs) bs
    | [] => .nil
    | b :: bs => .cons (bud_spec b) (list_spec bs)
end

private lemma make_spec (o : Field) (bs : List Bud) (ho : packedWidth o = bs.length) :
    let e := describe (makeBud o bs)
    e.plane = planes (describeList bs) .leaf ∧
      e.label = o ∧ e.below = fields (describeList bs) := by
  cases o with
  | none =>
    have : bs = [] := List.length_eq_zero_iff.mp ho.symm
    subst bs
    exact ⟨rfl, rfl, rfl⟩
  | some t =>
    cases bs with
    | nil => simp [packedWidth] at ho
    | cons b bs =>
      have hm : bs.length = marks t := (Nat.add_right_cancel ho).symm
      have ht := (read_fill t bs hm).1
      have hs := describe_entries (fill t bs)
      rw [entries_fill] at hs
      simp [makeBud, describe, describeList, ht, ← hs]

private lemma read_correct (p : Plane) (xs : List Field)
    (hw : xs.map packedWidth = childDegrees p) :
    let es := describeList (readForest p xs)
    planes es .leaf = p ∧ fields es = xs := by
  induction p generalizing xs with
  | leaf =>
    have h : xs = [] := by simpa [childDegrees] using hw
    subst xs
    exact ⟨rfl, rfl⟩
  | snoc s c sl cl =>
    obtain ⟨as, bs, rfl, ha, hb⟩ := List.map_eq_append_iff.mp hw
    cases bs with
    | nil => simp at hb
    | cons o os =>
      obtain ⟨ho, hos⟩ := List.cons.inj hb
      obtain ⟨ps, fs⟩ := sl as ha
      obtain ⟨pc, fc⟩ := cl os hos
      have len : (childDegrees s).length = as.length := by simp [← ha]
      have hc := (forest_spec (list_spec (readForest c os)) .leaf [] rfl).2.1
      have hn : degree c = (readForest c os).length := by simpa [pc, degree] using hc
      obtain ⟨pm, fm, bm⟩ := make_spec o (readForest c os) (ho.trans hn)
      simp only [read_snoc _ _ _ _ _ len, describeList_append, describeList]
      constructor
      · unfold planes
        rw [List.foldl_append]
        change (planes (describeList (readForest s as)) .leaf).snoc
          (describe (makeBud o (readForest c os))).plane = _
        rw [ps, pm, pc]
      · unfold fields
        rw [List.flatMap_append]
        simp only [List.flatMap_cons, List.flatMap_nil, List.append_nil]
        change fields (describeList (readForest s as)) ++
          (describe (makeBud o (readForest c os))).label ::
          (describe (makeBud o (readForest c os))).below = _
        rw [fs, fm, bm, fc]

private def pack (g : Code) : Layout Field :=
  ⟨toBinary (planes (describeCode g) .leaf), some (outline g) :: fields (describeCode g)⟩

private def unpack (a : Layout Field) : Code :=
  fill ((a.fields.headD none).getD (.tip 0)) (readForest (toPlane a.skeleton) a.fields.tail)

/-- Serializing a code gives the shifted root arity and all nonroot arities. -/
private theorem pack_spec (g : Code) :
    widthsOK packedWidth (pack g) ∧ weight packedSize (pack g) = Code.weight g ∧
      unpack (pack g) = g := by
  let p := planes (describeCode g) .leaf
  have hp := toPlane_toBinary p
  have hn := skeleton_size (toBinary p)
  rw [hp] at hn
  obtain ⟨hw, hd, hr, hz⟩ := forest_spec (code_spec g) .leaf [] rfl
  simp only [List.nil_append, degree, nonrootCount, Nat.zero_add, readForest] at hw hd hr hz
  change _ = childDegrees p at hw
  change degree p = _ at hd
  change nonrootCount p + _ = _ at hz
  refine ⟨?_, ?_, ?_⟩
  · change (some (outline g) :: fields (describeCode g)).map packedWidth = gaps (post (toBinary p))
    simp [skeleton_degrees, hp, degrees, bump, packedWidth, hw, hd, entries_length]
  · change lowCount (toBinary p) + (packedSize (some (outline g)) +
      fieldWeight (fields (describeCode g))) = Code.weight g
    rw [← hn, code_weight]
    change _ + (lowCount (outline g) + _) = _
    omega
  · change fill (outline g) (readForest (toPlane (toBinary p)) (fields (describeCode g))) = g
    rw [hp, hr, fill_read]

/-- With the prescribed widths, parsing reconstructs the skeleton and every field. -/
private theorem unpack_spec (a : Layout Field) (ha : widthsOK packedWidth a) :
    pack (unpack a) = a := by
  obtain ⟨b, fs⟩ := a
  change fs.map packedWidth = gaps (post b) at ha
  rw [skeleton_degrees, degrees, bump] at ha
  cases fs with
  | nil => simp at ha
  | cons o xs =>
    obtain ⟨ho, hw⟩ := List.cons.inj ha
    cases o with
    | none => simp [packedWidth] at ho
    | some t =>
      let bs := readForest (toPlane b) xs
      obtain ⟨hp, hf⟩ := read_correct (toPlane b) xs hw
      change planes (describeList bs) .leaf = toPlane b at hp
      change fields (describeList bs) = xs at hf
      have hd := (forest_spec (list_spec bs) .leaf [] rfl).2.1
      change degree (planes (describeList bs) .leaf) = _ at hd
      rw [show planes (describeList bs) .leaf = toPlane b from hp, degree, Nat.zero_add] at hd
      have ht := (read_fill t bs (hd.symm.trans (Nat.add_right_cancel ho).symm)).1
      change pack (fill t bs) = _
      have es : describeCode (fill t bs) = describeList bs := by
        rw [← describe_entries, entries_fill]
      simp [pack, ht, es, hp, hf, toBinary_toPlane]

/-- A packed skeleton and its fields determine a code of exactly the same weight. -/
def layoutEquiv (n : Nat) : Packed n ≃ {g : Code // Code.weight g = n} where
  toFun a := ⟨unpack a.val, by
    rw [← (pack_spec (unpack a.val)).2.1, unpack_spec a.val a.property.1, a.property.2]⟩
  invFun r := ⟨pack r.val, (pack_spec r.val).1, (pack_spec r.val).2.1.trans r.property⟩
  left_inv a := Subtype.ext (unpack_spec a.val a.property.1)
  right_inv r := Subtype.ext (pack_spec r.val).2.2

end StackPlaneEquiv
