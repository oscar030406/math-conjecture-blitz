import StackLayouts
import Mathlib.Data.List.Sort

namespace StackInputEquiv
open CyclicStack.StackMachine StackGroups StackLayouts

abbrev Input (n : Nat) := {p : List Nat // p.Perm (List.range' 1 (n + 1)) ∧
  westStack (firstStack p) = List.range' 1 (n + 1)}

def ungroup : Fields → List Event
  | .last ss => ss.map Event.slot
  | .next ss k rest => ss.map Event.slot ++ .high k :: ungroup rest

lemma ungroup_add (t : Tree) (f : Fields) : ungroup (f.addSlot t) = .slot t :: ungroup f := by
  cases f <;> rfl

lemma ungroup_group (es : List Event) : ungroup (group es) = es := by
  induction es with
  | nil => rfl
  | cons e es ih => cases e <;> simp [group, ungroup, ungroup_add, ih]

lemma group_ungroup (f : Fields) : group (ungroup f) = f := by
  induction f with
  | last ss => induction ss <;> simp_all [ungroup, group, Fields.addSlot]
  | next ss k f ih => induction ss <;> simp_all [ungroup, group, Fields.addSlot]

lemma decorate_exists (s : StackDecorations.Low Unit) (es : List Event)
    (h : es.map Event.token = StackSkeleton.post s) :
    ∃ d, shape d = s ∧ events d = es := by
  induction s generalizing es with
  | tip =>
    obtain ⟨e, rfl, token⟩ := List.map_eq_singleton_iff.mp h
    cases e with
    | slot t => exact ⟨.slot t, rfl, rfl⟩
    | high => cases token
  | fork l r il ir =>
    obtain ⟨v, w, rfl, hv, hw⟩ := List.map_eq_append_iff.mp h
    obtain ⟨le, re, rfl, hl, hr⟩ := List.map_eq_append_iff.mp hv
    obtain ⟨dl, sl, el⟩ := il le hl
    obtain ⟨dr, sr, er⟩ := ir re hr
    obtain ⟨e, rfl, token⟩ := List.map_eq_singleton_iff.mp hw
    cases e with
    | slot => cases token
    | high key => exact ⟨.high dl key dr, by simp [shape, sl, sr], by simp [events, el, er]⟩

private lemma decorated_unique (d e : Decorated) (hs : shape d = shape e)
    (he : events d = events e) : d = e := by
  have h := read_events d []
  rw [hs, he, read_events] at h
  simpa using h.symm

def ascending (ss : List Tree) := (lowWord ss).mergeSort (fun x y => decide (x ≤ y))

lemma ascending_perm (ss : List Tree) : (ascending ss).Perm (lowWord ss) := List.mergeSort_perm ..

lemma ascending_le (ss : List Tree) : (ascending ss).Pairwise (· ≤ ·) :=
  List.pairwise_mergeSort' (· ≤ ·) _

def ordered (a : Nat) : Fields → List Nat
  | .last ss => ascending ss ++ [a]
  | .next ss h f => (ascending ss ++ ordered a f) ++ [h]

lemma ordered_perm (a : Nat) (f : Fields) : (ordered a f).Perm (f.word ++ [a]) := by
  induction f with
  | last ss => exact (ascending_perm ss).append_right _
  | next ss h f ih =>
    have p := (ih.append_right [h]).trans (List.perm_append_singleton h _)
    simpa only [ordered, Fields.word, List.append_assoc, List.cons_append] using (ascending_perm ss).append p

def FieldLocal (ss : List Tree) : Prop :=
  StackAvoidance.Avoids231 (lowWord ss) ∧ ∀ t ∈ ss, t.post.Pairwise (· > ·)

def localFields (f : Fields) := ∀ ss ∈ parts f, FieldLocal ss

private lemma ordered_mem (a : Nat) (f : Fields) (x : Nat) :
    x ∈ ordered a f ↔ x ∈ f.word ∨ x = a := by
  rw [(ordered_perm a f).mem_iff, List.mem_append, List.mem_singleton]

lemma ordered_le (a : Nat) (f : Fields) (ht : f.typed a) (hg : f.good) :
    (ordered a f).Pairwise (· ≤ ·) := by
  induction f with
  | last ss =>
    refine List.pairwise_append.mpr ⟨ascending_le _, by simp, ?_⟩
    intro x hx y hy
    simpa only [List.mem_singleton.mp hy] using (ht x ((ascending_perm _).mem_iff.mp hx)).le
  | next ss h f ih =>
    obtain ⟨low, high, typed⟩ := ht
    obtain ⟨_, good, highOrder, lowOrder⟩ := hg
    have cross : ∀ x ∈ ascending ss, ∀ y ∈ ordered a f, x ≤ y := by
      intro x hx y hy
      have hx := (ascending_perm ss).mem_iff.mp hx
      rcases (ordered_mem a f y).mp hy with hy | rfl
      · exact (lowOrder _ hx _ hy).le
      · exact (low _ hx).le
    refine List.pairwise_append.mpr ⟨List.pairwise_append.mpr ⟨ascending_le _, ih typed good, cross⟩,
      by simp, ?_⟩
    intro x hx y hy
    simp only [List.mem_singleton] at hy
    subst y
    rcases List.mem_append.mp hx with hx | hx
    · exact (low x ((ascending_perm _).mem_iff.mp hx)).le.trans high.le
    · rcases (ordered_mem a f x).mp hx with hx | rfl
      · exact (highOrder _ hx).le
      · exact high.le

lemma typed_good_of_ordered (a : Nat) (f : Fields) (localOK : localFields f)
    (sorted : (ordered a f).Pairwise (· < ·)) : f.typed a ∧ f.good := by
  induction f with
  | last ss =>
    refine ⟨?_, (localOK ss (by simp [parts])).1⟩
    intro x hx
    exact (List.pairwise_append.mp sorted).2.2 x ((ascending_perm _).mem_iff.mpr hx) a (by simp)
  | next ss h f ih =>
    obtain ⟨pair, _, beforeHigh⟩ := List.pairwise_append.mp sorted
    obtain ⟨_, tailSorted, beforeTail⟩ := List.pairwise_append.mp pair
    have member : ∀ x ∈ f.word, x ∈ ordered a f := fun x hx => (ordered_mem a f x).mpr (.inl hx)
    have pivot := (ordered_mem a f a).mpr (.inr rfl)
    obtain ⟨typed, good⟩ := ih (fun u hu => localOK u (List.mem_cons_of_mem ss hu)) tailSorted
    refine ⟨⟨fun x hx => beforeTail x ((ascending_perm _).mem_iff.mpr hx) a pivot,
        beforeHigh a (List.mem_append_right _ pivot) h (by simp), typed⟩,
      (localOK ss (by simp [parts])).1, good, ?_, ?_⟩
    · intro y hy
      exact beforeHigh y (List.mem_append_right _ (member y hy)) h (by simp)
    · intro x hx y hy
      exact beforeTail x ((ascending_perm _).mem_iff.mpr hx) y (member y hy)

lemma ordered_range (a : Nat) (f : Fields) (n : Nat) (typed : f.typed a) (good : f.good)
    (perm : (f.word ++ [a]).Perm (List.range' 1 (n+1))) :
    ordered a f = List.range' 1 (n+1) :=
  List.Perm.eq_of_pairwise' (ordered_le a f typed good) (List.pairwise_le_range' 1)
    ((ordered_perm a f).trans perm)

private lemma cut_interval (x y : List Nat) (s n : Nat) (h : x ++ y = List.range' s n) :
    x = List.range' s x.length ∧ y = List.range' (s + x.length) y.length := by
  have len := congrArg List.length h
  simp only [List.length_append, List.length_range'] at len
  rw [← len, ← List.range'_append_1] at h
  exact ⟨List.append_inj_left h (by simp), List.append_inj_right h (by simp)⟩

def readFields (c : Nat) : List (List Tree) → Option (Nat × Fields)
  | [] => none
  | ss :: rest =>
    match readFields (c + rawSize ss) rest with
    | none => some (c + rawSize ss, .last ss)
    | some (a, tail) => some (a, .next ss (c + rawSize ss + tail.word.length + 1) tail)

lemma asc_len (ss : List Tree) : (ascending ss).length = rawSize ss := (ascending_perm ss).length_eq

lemma ord_len (a : Nat) (f : Fields) : (ordered a f).length = f.word.length + 1 := by
  simpa using (ordered_perm a f).length_eq

private lemma normal_of_interval (c : Nat) (ss : List Tree) (h : FieldLocal ss)
    (int : ascending ss = List.range' c (rawSize ss)) : normal c ss :=
  ⟨(ascending_perm ss).symm.trans (int ▸ List.Perm.refl _), h⟩

private lemma ascending_of_normal (c : Nat) (ss : List Tree) (h : normal c ss) :
    ascending ss = List.range' c (rawSize ss) :=
  List.Perm.eq_of_pairwise' (ascending_le _) (List.pairwise_le_range' 1)
    ((ascending_perm _).trans h.1)

lemma parts_spec (c a : Nat) (f : Fields) (localOK : localFields f)
    (interval : ordered a f = List.range' c (f.word.length + 1)) :
    normalFields c (parts f) ∧ readFields c (parts f) = some (a, f) := by
  induction f generalizing c with
  | last ss =>
    obtain ⟨lhs, rhs⟩ := cut_interval (ascending ss) [a] _ _ interval
    rw [asc_len] at lhs rhs
    have hk : a = c + rawSize ss := by
      simpa [List.range'_succ] using congrArg (fun xs : List Nat => xs.headD 0) rhs
    exact ⟨⟨normal_of_interval c ss (localOK ss (by simp [parts])) lhs, trivial⟩,
      by simp [readFields, parts, hk]⟩
  | next ss k f ih =>
    obtain ⟨left, right⟩ := cut_interval (ascending ss ++ ordered a f) [k] _ _ interval
    obtain ⟨sh, st⟩ := cut_interval (ascending ss) (ordered a f) _ _ left
    simp only [asc_len, ord_len] at sh st
    have hk : k = c + rawSize ss + f.word.length + 1 := by
      have eq := congrArg (fun xs : List Nat => xs.headD 0) right
      simp [List.range'_succ, asc_len, ord_len] at eq
      omega
    obtain ⟨hnf, hi⟩ := ih (c + rawSize ss) (fun s hs => localOK s (.tail _ hs)) st
    exact ⟨⟨normal_of_interval c ss (localOK ss (by simp [parts])) sh, hnf⟩,
      by simp [parts, readFields, hi, hk]⟩

lemma read_none (c : Nat) (ss : List (List Tree)) : readFields c ss = none ↔ ss = [] := by
  cases ss with
  | nil => simp [readFields]
  | cons s ss => cases h : readFields (c+rawSize s) ss <;> simp [readFields, h]

lemma read_spec (c : Nat) (xs : List (List Tree)) (normalOK : normalFields c xs)
    (a : Nat) (f : Fields) (read : readFields c xs = some (a,f)) :
    parts f = xs ∧ localFields f ∧ ordered a f = List.range' c (f.word.length+1) := by
  induction xs generalizing c a f with
  | nil => simp [readFields] at read
  | cons s xs ih =>
    have hs := ascending_of_normal c s normalOK.1
    have hc : FieldLocal s := normalOK.1.2
    cases htail : readFields (c + rawSize s) xs with
    | none =>
      have he := (read_none _ _).mp htail
      subst xs
      simp only [readFields, Option.some.injEq, Prod.mk.injEq] at read
      obtain ⟨rfl, rfl⟩ := read
      refine ⟨rfl, by simpa [localFields, parts] using hc, ?_⟩
      exact (List.range'_1_concat (s := c) (n := rawSize s)).symm ▸
        (congrArg (· ++ [c + rawSize s]) hs)
    | some q =>
      obtain ⟨p, tail⟩ := q
      obtain ⟨hi, hl, ho⟩ := ih (c + rawSize s) normalOK.2 p tail htail
      simp only [readFields, htail, Option.some.injEq, Prod.mk.injEq] at read
      obtain ⟨rfl, rfl⟩ := read
      refine ⟨by simp [parts, hi], by simpa [localFields, parts] using And.intro hc hl, ?_⟩
      simp only [ordered, hs, ho, Fields.word, List.length_append, List.length_cons]
      rw [List.range'_append_1, List.range'_1_concat]
      simp only [rawSize]
      congr 2
      omega

def highKeys : Fields → List Nat
  | .last _ => []
  | .next _ k f => k :: highKeys f

lemma low_prefix_highs (ss : List Tree) (es : List Event) :
    highsIn (ss.map Event.slot ++ es) = highsIn es := by
  induction ss with
  | nil => rfl
  | cons t ss ih => exact ih

lemma highs_ungroup (f : Fields) : highsIn (ungroup f) = highKeys f := by
  induction f with
  | last ss => simp [ungroup, highKeys, highsIn]
  | next ss k f ih =>
    rw [ungroup, low_prefix_highs]
    change k :: highsIn (ungroup f) = k :: highKeys f
    rw [ih]

lemma slot_ungroup (f : Fields) (t : Tree) :
    Event.slot t ∈ ungroup f ↔ ∃ ss ∈ parts f, t ∈ ss := by
  induction f with
  | last ss => simp [ungroup, parts]
  | next ss k f ih => simp [ungroup, parts, ih]

private lemma slot_group (es : List Event) (t : Tree) :
    Event.slot t ∈ es ↔ ∃ ss ∈ parts (group es), t ∈ ss := by
  simpa only [ungroup_group] using slot_ungroup (group es) t

private lemma grouped_high_tape (d : Decorated) : highKeys (group (events d)) = highTape d := by
  rw [← highs_ungroup, ungroup_group, highTape]

lemma high_mem (f : Fields) (y : Nat) (hy : y ∈ highKeys f) : y ∈ f.word := by
  induction f with
  | last => simp [highKeys] at hy
  | next ss h f ih =>
    rcases List.mem_cons.mp hy with rfl | hm
    · simp [Fields.word]
    · simp [Fields.word, ih hm]

lemma high_desc (f : Fields) (good : f.good) :
    (highKeys f).Pairwise (· > ·) := by
  induction f with
  | last => exact .nil
  | next ss k f ih =>
    exact List.pairwise_cons.mpr ⟨fun y hy => good.2.2.1 y (high_mem f y hy), ih good.2.1⟩

lemma low_heap (a : Nat) (t : Tree) (low : ∀ x ∈ t.post, x < a)
    (desc : t.post.Pairwise (· > ·)) : t.heap a := by
  induction t with
  | empty => trivial
  | node l k r il ir =>
    obtain ⟨both, _, rootBelow⟩ := List.pairwise_append.mp desc
    obtain ⟨lh, rh, _⟩ := List.pairwise_append.mp both
    have kl := low k (by simp [Tree.post])
    refine ⟨?_, il (fun x hx => low x (by simp [Tree.post, hx])) lh,
      ir (fun x hx => low x (by simp [Tree.post, hx])) rh⟩
    intro y hy
    have inpost := ((post_perm_inorder l).append (post_perm_inorder r)).mem_iff.mpr hy
    have below := rootBelow y inpost k (by simp)
    have yl := low y (List.mem_append_left _ inpost)
    unfold Before; omega

lemma key_before (a k : Nat) (d : Decorated) (hk : a < k)
    (typed : ∀ e ∈ events d, e.typed a) (desc : ∀ x ∈ highTape d, k < x) :
    ∀ x ∈ (plug d).inorder, Before a k x := by
  intro x hx
  have ho := (post_perm_inorder (plug d)).mem_iff.mpr hx
  rw [← event_words] at ho
  obtain ⟨e, he, hh⟩ := List.mem_flatMap.mp ho
  cases e with
  | slot t =>
    have bound := typed (.slot t) he x hh
    unfold Before; omega
  | high y =>
    have eq := List.mem_singleton.mp hh
    subst x
    have hm : y ∈ highTape d := List.mem_filterMap.mpr ⟨.high y, he, rfl⟩
    have upper := desc y hm
    unfold Before; omega

lemma heap_of_tapes (a : Nat) (d : Decorated) (typed : ∀ e ∈ events d, e.typed a)
    (lowDesc : ∀ t, Event.slot t ∈ events d → t.post.Pairwise (· > ·))
    (desc : (highTape d).Pairwise (· > ·)) : (plug d).heap a := by
  induction d with
  | slot t => exact low_heap _ _ (typed (.slot t) (by simp [events])) (lowDesc t (by simp [events]))
  | high l k r il ir =>
    have tl : ∀ e ∈ events l, e.typed a := fun e he => typed e (by simp [events, he])
    have tr : ∀ e ∈ events r, e.typed a := fun e he => typed e (by simp [events, he])
    have hk : a < k := typed (.high k) (by simp [events])
    have hd : (highTape l ++ highTape r ++ [k]).Pairwise (· > ·) := by
      simpa [highTape, highsIn, events] using desc
    obtain ⟨both, _, hroot⟩ := List.pairwise_append.mp hd
    obtain ⟨lh, rh, _⟩ := List.pairwise_append.mp both
    refine ⟨?_, il tl (fun t hm => lowDesc t (by simp [events, hm])) lh,
      ir tr (fun t hm => lowDesc t (by simp [events, hm])) rh⟩
    intro x hx
    rcases List.mem_append.mp hx with xl | xr
    · exact key_before a k l hk tl (fun y hy => hroot y (List.mem_append_left _ hy) k (by simp)) x xl
    · exact key_before a k r hk tr (fun y hy => hroot y (List.mem_append_right _ hy) k (by simp)) x xr

def validData (n a : Nat) (d : Decorated) : Prop :=
  localFields (group (events d)) ∧ ordered a (group (events d)) = List.range' 1 (n+1)

def Semantic (n : Nat) := {q : Nat × Decorated // validData n q.1 q.2}

def original : List Nat → Nat × Decorated
  | [] => (0, .slot .empty)
  | a :: w => (a, cut a (cartesian a w))

def restore (q : Nat × Decorated) := q.1 :: (plug q.2).inorder

lemma field_avoids (f : Fields) (good : f.good) :
    ∀ ss ∈ parts f, StackAvoidance.Avoids231 (lowWord ss) := by
  induction f with
  | last ss => simpa [parts, Fields.good] using good
  | next ss k f ih => simpa [parts] using And.intro good.1 (ih good.2.1)

lemma group_flat (d : Decorated) : (group (events d)).word = (plug d).post := by
  rw [group_word, event_words]

private lemma group_perm_restore (a : Nat) (d : Decorated) :
    ((group (events d)).word ++ [a]).Perm (restore (a, d)) := by
  rw [group_flat]
  exact ((post_perm_inorder _).append_right [a]).trans (List.perm_append_singleton a _)

lemma source_valid (n : Nat) (p : Input n) : validData n (original p.1).1 (original p.1).2 := by
  obtain ⟨w, hp, sorted⟩ := p
  cases w with
  | nil => have len := hp.length_eq; simp at len
  | cons a w =>
    change validData n a (cut a (cartesian a w))
    let t := cartesian a w
    let d := cut a t
    let f := group (events d)
    have nd := hp.nodup_iff.mpr (List.nodup_range' 1)
    obtain ⟨ha, hw⟩ := List.nodup_cons.mp nd
    obtain ⟨hin, heap⟩ := cartesian_spec a w hw
    have te := events_typed a t heap (by rwa [hin])
    have typed : f.typed a := (group_typed a _).mpr te
    have perm : (f.word ++ [a]).Perm (List.range' 1 (n+1)) := by
      apply (group_perm_restore a d).trans
      change (a :: (plug (cut a t)).inorder).Perm _
      rw [plug_cut, show t.inorder = w from hin]
      exact hp
    have nd' := (List.nodup_append.mp (perm.nodup_iff.mpr (List.nodup_range' 1))).1
    have word : f.word = t.post := by
      apply (group_flat d).trans
      change (plug (cut a t)).post = t.post
      rw [plug_cut]
    have ok := (literal_success_iff_post (n+1) a w hp).mp sorted
    have good := (fields_iff a f typed nd').mp (word ▸ ok)
    refine ⟨?_, ordered_range a f n typed good perm⟩
    intro ss hs
    refine ⟨field_avoids f good ss hs, ?_⟩
    intro t ht
    exact low_slot_decreasing a _ t heap (List.triplewise_append.mp ok).1 (word ▸ nd') te
      ((slot_group (events d) t).mpr ⟨ss, hs, ht⟩)

lemma data_restores (n a : Nat) (d : Decorated) (valid : validData n a d) :
    let p := restore (a,d)
    p.Perm (List.range' 1 (n+1)) ∧
    westStack (firstStack p) = List.range' 1 (n+1) ∧ original p = (a,d) := by
  obtain ⟨loc, he⟩ := valid
  let f := group (events d)
  obtain ⟨typed, good⟩ := typed_good_of_ordered a f loc (by
    change (ordered a (group (events d))).Pairwise _
    rw [he]
    exact List.pairwise_lt_range' 1)
  have tev := (group_typed a (events d)).mp typed
  have high : (highTape d).Pairwise (· > ·) := grouped_high_tape d ▸ high_desc f good
  have heap := heap_of_tapes a d tev (by
    intro t ht
    obtain ⟨ss, hs, hm⟩ := (slot_group (events d) t).mp ht
    exact (loc ss hs).2 t hm) high
  have permOut := (ordered_perm a f).symm
  rw [show ordered a f = _ from he] at permOut
  have word : f.word = (plug d).post := group_flat d
  have pr := (group_perm_restore a d).symm.trans permOut
  refine ⟨pr, ?_, ?_⟩
  · apply (literal_success_iff_post (n+1) a (plug d).inorder pr).mpr
    rw [cartesian_inorder a _ heap, ← word]
    exact (fields_iff a f typed (List.nodup_append.mp (permOut.nodup_iff.mpr (List.nodup_range' 1))).1).mpr good
  · change (a, cut a (cartesian a (plug d).inorder)) = (a, d)
    rw [cartesian_inorder a _ heap, cut_plug a d tev]

def sourceEquiv (n : Nat) : Input n ≃ Semantic n where
  toFun p := ⟨original p.1, source_valid n p⟩
  invFun q := ⟨restore q.1, (data_restores _ _ _ q.2).1, (data_restores _ _ _ q.2).2.1⟩
  right_inv q := Subtype.ext (data_restores _ _ _ q.2).2.2
  left_inv p := by
    obtain ⟨w, hp, sorted⟩ := p
    apply Subtype.ext
    cases w with
    | nil => have len := hp.length_eq; simp at len
    | cons a w =>
      change a :: (plug (cut a (cartesian a w))).inorder = a :: w
      have nd := (List.nodup_cons.mp (hp.nodup_iff.mpr (List.nodup_range' 1))).2
      rw [plug_cut, (cartesian_spec a w nd).1]

private lemma fields_mass (f : Fields) :
    f.word.length = (highKeys f).length + ((parts f).map rawSize).sum := by
  induction f with
  | last ss => simp [Fields.word, highKeys, parts, rawSize]
  | next ss k f ih =>
    simp [Fields.word, highKeys, parts, ih, rawSize]
    omega

lemma high_tape_count (d : Decorated) :
    (highTape d).length = StackDecorations.lowCount (shape d) := by
  induction d <;>
    simp_all [highTape, highsIn, events, shape, StackDecorations.lowCount, Nat.add_assoc]

def layoutOf (d : Decorated) : Layout (List Tree) :=
  ⟨shape d, parts (group (events d))⟩

lemma layout_width (d : Decorated) : widthsOK List.length (layoutOf d) := by
  change (group (events d)).widths = StackSkeleton.gaps (StackSkeleton.post (shape d))
  rw [widths_group, event_tokens]

lemma layout_weight (d : Decorated) :
    weight rawSize (layoutOf d) = (group (events d)).word.length := by
  let f := group (events d)
  change StackDecorations.lowCount (shape d) + ((parts f).map rawSize).sum = _
  rw [← high_tape_count, ← grouped_high_tape]
  exact (fields_mass f).symm

lemma semantic_written (n a : Nat) (d : Decorated) (h : validData n a d) :
    normalFields 1 (layoutOf d).fields ∧
      readFields 1 (layoutOf d).fields = some (a, group (events d)) := by
  obtain ⟨loc, int⟩ := h
  have len := congrArg List.length int
  simp only [ord_len, List.length_range', Nat.add_right_cancel_iff] at len
  exact parts_spec 1 a _ loc (by simpa [len] using int)

def semRaw (n : Nat) (p : Semantic n) : Raw n := by
  obtain ⟨⟨a, d⟩, h⟩ := p
  refine ⟨layoutOf d, layout_width d, (semantic_written n a d h).1, ?_⟩
  have len := congrArg List.length h.2
  simpa only [layout_weight, ord_len, List.length_range', Nat.add_right_cancel_iff] using len

lemma semRaw_injective (n : Nat) : Function.Injective (semRaw n) := by
  rintro ⟨⟨a, d⟩, hd⟩ ⟨⟨b, e⟩, he⟩ eq
  have lay : layoutOf d = layoutOf e := congrArg Subtype.val eq
  have hs := congrArg Layout.skeleton lay
  have fi := congrArg Layout.fields lay
  have rd := (semantic_written n a d hd).2
  rw [fi, (semantic_written n b e he).2] at rd
  obtain ⟨ab, groups⟩ := Prod.mk.inj (Option.some.inj rd.symm)
  have ev := congrArg ungroup groups
  simp only [ungroup_group] at ev
  have same := decorated_unique d e hs ev
  apply Subtype.ext
  exact Prod.ext ab same

lemma semRaw_surjective (n : Nat) : Function.Surjective (semRaw n) := by
  rintro ⟨⟨sk, xs⟩, hw, hnorm, hm⟩
  change xs.map List.length = StackSkeleton.gaps (StackSkeleton.post sk) at hw
  have nonempty : xs ≠ [] := by
    intro he; rw [he] at hw; exact StackSkeleton.gaps_nonempty _ hw.symm
  obtain ⟨⟨a, f⟩, read⟩ := Option.ne_none_iff_exists'.mp ((read_none 1 xs).not.mpr nonempty)
  obtain ⟨written, loc, rang⟩ := read_spec 1 xs hnorm a f read
  have tags : (ungroup f).map Event.token = StackSkeleton.post sk := by
    apply StackSkeleton.gaps_injective
    rw [← widths_group, group_ungroup, Fields.widths, written, hw]
  obtain ⟨d, shapeEq, eventEq⟩ := decorate_exists sk _ tags
  have groupEq : group (events d) = f := by rw [eventEq, group_ungroup]
  have layoutEq : layoutOf d = ⟨sk,xs⟩ := by
    simp only [layoutOf, shapeEq, groupEq, written]
  have len := layout_weight d
  rw [layoutEq, groupEq, hm] at len
  have sem : validData n a d := by
    change localFields (group (events d)) ∧ ordered a (group (events d)) = _
    rw [groupEq]
    exact ⟨loc, by simpa [len] using rang⟩
  exact ⟨⟨(a,d), sem⟩, Subtype.ext layoutEq⟩

/-- Each sortable permutation is represented by its high skeleton and low
fields on consecutive intervals, including the final run of zero slots. -/
noncomputable def inputEquiv (n : Nat) : Input n ≃ Raw n :=
  (sourceEquiv n).trans (Equiv.ofBijective (semRaw n) ⟨semRaw_injective n, semRaw_surjective n⟩)

end StackInputEquiv
