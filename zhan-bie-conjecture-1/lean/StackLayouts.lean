import StackGroups
import StackDecorations

/-! Two interfaces for the global bijection. A postorder always retains its
last run of slots, including the zero after the final high label. -/
namespace StackLayouts

open CyclicStack.StackMachine
open StackDecorations (Low marks lowCount)

def rawSize (ss : List Tree) : Nat := (StackGroups.lowWord ss).length

def normal (c : Nat) (ss : List Tree) : Prop :=
  (StackGroups.lowWord ss).Perm (List.range' c (rawSize ss)) ∧
  StackAvoidance.Avoids231 (StackGroups.lowWord ss) ∧
  ∀ t ∈ ss, t.post.Pairwise (· > ·)

def normalFields : Nat → List (List Tree) → Prop
  | _, [] => True
  | c, ss :: rest => normal c ss ∧ normalFields (c + rawSize ss) rest

abbrev Field := Option (Low Nat)

def packedWidth : Field → Nat
  | none => 0
  | some t => marks t + 1

def packedSize : Field → Nat
  | none => 0
  | some t => lowCount t

structure Layout (α : Type) where
  skeleton : Low Unit
  fields : List α

def widthsOK {α : Type} (width : α → Nat) (p : Layout α) : Prop :=
  p.fields.map width = StackSkeleton.gaps (StackSkeleton.post p.skeleton)

def weight {α : Type} (size : α → Nat) (p : Layout α) : Nat :=
  lowCount p.skeleton + (p.fields.map size).sum

abbrev Raw (n : Nat) := {p : Layout (List Tree) //
  widthsOK List.length p ∧ normalFields 1 p.fields ∧ weight rawSize p = n}

abbrev Packed (n : Nat) := {p : Layout Field //
  widthsOK packedWidth p ∧ weight packedSize p = n}

abbrev Group (c k l : Nat) :=
  {ss : List Tree // ss.length = k ∧ rawSize ss = l ∧ normal c ss}

abbrev PackedGroup (k l : Nat) := {p : Field // packedWidth p = k ∧ packedSize p = l}

/-! Apply the local equivalence at the start of each field's consecutive
alphabet. Both directions advance by the same number of labels. -/
abbrev Family := ∀ c k l, Group c k l ≃ PackedGroup k l

private noncomputable def encode (f : Family) (c : Nat) (ss : List Tree) : Field := by
  classical
  exact if ok : normal c ss then (f c ss.length (rawSize ss) ⟨ss, rfl, rfl, ok⟩).val else none

private def decode (f : Family) (c : Nat) (p : Field) : List Tree :=
  ((f c (packedWidth p) (packedSize p)).symm ⟨p, rfl, rfl⟩).val

private lemma encode_at (f : Family) {c k l} (ss : Group c k l) :
    encode f c ss.val = (f c k l ss).val := by
  obtain ⟨ss, rfl, rfl, ok⟩ := ss
  simp [encode, ok]

private lemma decode_at (f : Family) (c : Nat) {k l} (p : PackedGroup k l) :
    decode f c p.val = ((f c k l).symm p).val := by
  obtain ⟨p, rfl, rfl⟩ := p
  rfl

private lemma encode_spec (f : Family) (c : Nat) (ss : List Tree) (h : normal c ss) :
    packedWidth (encode f c ss) = ss.length ∧ packedSize (encode f c ss) = rawSize ss ∧
    decode f c (encode f c ss) = ss := by
  let x : Group c ss.length (rawSize ss) := ⟨ss, rfl, rfl, h⟩
  let y := f c _ _ x
  have he : encode f c ss = y.val := encode_at f x
  rw [he, decode_at]
  exact ⟨y.property.1, y.property.2, congrArg Subtype.val ((f c _ _).symm_apply_apply x)⟩

private lemma decode_spec (f : Family) (c : Nat) (p : Field) :
    (decode f c p).length = packedWidth p ∧ rawSize (decode f c p) = packedSize p ∧
    normal c (decode f c p) ∧ encode f c (decode f c p) = p := by
  let y : PackedGroup (packedWidth p) (packedSize p) := ⟨p, rfl, rfl⟩
  let x := (f c _ _).symm y
  have hd : decode f c p = x.val := decode_at f c y
  rw [hd, encode_at f x]
  exact ⟨x.property.1, x.property.2.1, x.property.2.2,
    congrArg Subtype.val ((f c _ _).apply_symm_apply y)⟩

private noncomputable def encodeFields (f : Family) (c : Nat) : List (List Tree) → List Field
  | [] => []
  | ss :: rest => encode f c ss :: encodeFields f (c + rawSize ss) rest

private def decodeFields (f : Family) (c : Nat) : List Field → List (List Tree)
  | [] => []
  | p :: rest => decode f c p :: decodeFields f (c + packedSize p) rest

private lemma encode_fields (f : Family) (c : Nat) (xs : List (List Tree))
    (h : normalFields c xs) :
    (encodeFields f c xs).map packedWidth = xs.map List.length ∧
    (encodeFields f c xs).map packedSize = xs.map rawSize ∧
    decodeFields f c (encodeFields f c xs) = xs := by
  induction xs generalizing c with
  | nil => exact ⟨rfl, rfl, rfl⟩
  | cons ss xs ih =>
    obtain ⟨w, s, e⟩ := encode_spec f c ss h.1
    obtain ⟨w', s', e'⟩ := ih (c + rawSize ss) h.2
    simp [encodeFields, decodeFields, w, s, e, w', s', e']

private lemma decode_fields (f : Family) (c : Nat) (xs : List Field) :
    (decodeFields f c xs).map List.length = xs.map packedWidth ∧
    (decodeFields f c xs).map rawSize = xs.map packedSize ∧
    normalFields c (decodeFields f c xs) ∧ encodeFields f c (decodeFields f c xs) = xs := by
  induction xs generalizing c with
  | nil => exact ⟨rfl, rfl, True.intro, rfl⟩
  | cons p xs ih =>
    obtain ⟨w, s, g, e⟩ := decode_spec f c p
    obtain ⟨w', s', g', e'⟩ := ih (c + packedSize p)
    simp [decodeFields, encodeFields, normalFields, w, s, g, e, w', s', g', e']

/-- The shared length of each field preserves its width and total weight. -/
noncomputable def liftFields (f : Family) (n : Nat) : Raw n ≃ Packed n where
  toFun := fun ⟨⟨b, fs⟩, hw, hn, hs⟩ => by
    obtain ⟨w, s, _⟩ := encode_fields f 1 fs hn
    refine ⟨⟨b, encodeFields f 1 fs⟩, w.trans hw, ?_⟩
    simpa [weight, s] using hs
  invFun := fun ⟨⟨b, fs⟩, hw, hs⟩ => by
    obtain ⟨w, s, g, _⟩ := decode_fields f 1 fs
    refine ⟨⟨b, decodeFields f 1 fs⟩, w.trans hw, g, ?_⟩
    simpa [weight, s] using hs
  left_inv := by
    rintro ⟨⟨b, fs⟩, _, hn, _⟩
    exact Subtype.ext (congrArg (Layout.mk b) (encode_fields f 1 fs hn).2.2)
  right_inv := by
    rintro ⟨⟨b, fs⟩, _, _⟩
    exact Subtype.ext (congrArg (Layout.mk b) (decode_fields f 1 fs).2.2.2)

end StackLayouts
