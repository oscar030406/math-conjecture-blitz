import StackMachine
import StackSkeleton

/-! The first letter is the pivot. A slot retains its whole low Cartesian subtree,
including an empty subtree. Consecutive slots before the next high letter form
one field, in the same order as the actual stack output. -/
namespace StackGroups
open CyclicStack.StackMachine
open StackAvoidance

inductive Decorated where
  | slot (low : Tree)
  | high (l : Decorated) (key : ℕ) (r : Decorated)

def cut (a : ℕ) : Tree → Decorated
  | .empty => .slot .empty
  | .node l k r =>
    if a < k then .high (cut a l) k (cut a r) else .slot (.node l k r)

def plug : Decorated → Tree
  | .slot t => t
  | .high l k r => .node (plug l) k (plug r)

def shape : Decorated → StackDecorations.Low Unit
  | .slot _ => .tip ()
  | .high l _ r => .fork (shape l) (shape r)

inductive Event where
  | slot (t : Tree)
  | high (k : ℕ)

def events : Decorated → List Event
  | .slot t => [.slot t]
  | .high l k r => events l ++ events r ++ [.high k]

def Event.token : Event → Bool
  | .slot _ => true
  | .high _ => false

def Event.word : Event → List ℕ
  | .slot t => t.post
  | .high k => [k]

def Event.typed (a : ℕ) : Event → Prop
  | .slot t => ∀ y ∈ t.post, y < a
  | .high k => a < k

inductive Fields where
  | last (slots : List Tree)
  | next (slots : List Tree) (high : ℕ) (rest : Fields)

def Fields.addSlot (t : Tree) : Fields → Fields
  | .last ss => .last (t :: ss)
  | .next ss h tail => .next (t :: ss) h tail

def group : List Event → Fields
  | [] => .last []
  | .slot t :: es => (group es).addSlot t
  | .high k :: es => .next [] k (group es)

def lowWord (ss : List Tree) : List ℕ := ss.flatMap Tree.post

def Fields.word : Fields → List ℕ
  | .last ss => lowWord ss
  | .next ss h tail => lowWord ss ++ h :: tail.word

def parts : Fields → List (List Tree)
  | .last ss => [ss]
  | .next ss _ tail => ss :: parts tail

def Fields.widths (f : Fields) : List ℕ := (parts f).map List.length

def Fields.typed (a : ℕ) : Fields → Prop
  | .last ss => ∀ y ∈ lowWord ss, y < a
  | .next ss h tail => (∀ y ∈ lowWord ss, y < a) ∧ a < h ∧ tail.typed a

/-- Each field avoids 231. Its low labels precede the low labels of later fields
in value, and each high label exceeds every later high label. -/
def Fields.good : Fields → Prop
  | .last ss => Avoids231 (lowWord ss)
  | .next ss h tail =>
    Avoids231 (lowWord ss) ∧ tail.good ∧
    (∀ y ∈ tail.word, y < h) ∧ (∀ x ∈ lowWord ss, ∀ y ∈ tail.word, x < y)

theorem plug_cut (a : ℕ) (t : Tree) : plug (cut a t) = t := by
  induction t with
  | empty => rfl
  | node l k r il ir =>
    by_cases hk : a < k <;> simp [cut, plug, hk, il, ir]

theorem post_perm_inorder (t : Tree) : t.post.Perm t.inorder := by
  induction t with
  | empty => exact .refl _
  | node l k r il ir =>
    have p := (ir.append_right [k]).trans (List.perm_append_singleton _ _)
    simpa [Tree.post, Tree.inorder, List.append_assoc] using il.append p

theorem events_typed (a : ℕ) (t : Tree) (heap : t.heap a) (ha : a ∉ t.inorder) :
    ∀ e ∈ events (cut a t), e.typed a := by
  induction t with
  | empty => simp [cut, events, Event.typed, Tree.post]
  | node l k r il ir =>
    have hal : a ∉ l.inorder := fun h => ha (by simp [Tree.inorder, h])
    have har : a ∉ r.inorder := fun h => ha (by simp [Tree.inorder, h])
    have hka : k ≠ a := fun h => ha (by simp [Tree.inorder, h])
    obtain ⟨hr, hlheap, hrheap⟩ := heap
    by_cases high : a < k
    · intro e he
      simp only [cut, high, ↓reduceIte, events, List.mem_append, List.mem_singleton] at he
      rcases he with (he | he) | rfl
      · exact il hlheap hal e he
      · exact ir hrheap har e he
      · exact high
    · simp only [cut, high, ↓reduceIte, events, List.mem_singleton, forall_eq, Event.typed]
      intro y hy
      have hm := (post_perm_inorder (.node l k r)).mem_iff.mp hy
      have hne : y ≠ a := fun he => ha (he ▸ hm)
      simp only [Tree.inorder, List.mem_append, List.mem_cons] at hm
      rcases hm with hm | rfl | hm
      · have hh := hr y (List.mem_append_left _ hm)
        unfold Before at hh; omega
      · omega
      · have hh := hr y (List.mem_append_right _ hm)
        unfold Before at hh; omega

theorem event_words (d : Decorated) : (events d).flatMap Event.word = (plug d).post := by
  induction d with
  | slot t => simp [events, plug, Event.word]
  | high l k r il ir => simp [events, plug, Tree.post, Event.word, il, ir]

theorem event_tokens (d : Decorated) :
    (events d).map Event.token = StackSkeleton.post (shape d) := by
  induction d with
  | slot t => rfl
  | high l k r il ir => simp [events, shape, StackSkeleton.post, Event.token, il, ir]

private lemma word_add (t : Tree) (f : Fields) :
    (f.addSlot t).word = t.post ++ f.word := by
  cases f <;> simp [Fields.addSlot, Fields.word, lowWord, List.append_assoc]

theorem group_word (ev : List Event) : (group ev).word = ev.flatMap Event.word := by
  induction ev with
  | nil => rfl
  | cons e ev ih =>
    cases e <;> simp [group, word_add, Fields.word, lowWord, Event.word, ih]

private lemma typed_add (a : ℕ) (t : Tree) (f : Fields) :
    (f.addSlot t).typed a ↔ (Event.slot t).typed a ∧ f.typed a := by
  cases f <;> simp only [Fields.addSlot, Fields.typed, Event.typed, lowWord, List.flatMap_cons,
    List.forall_mem_append, and_assoc]

theorem group_typed (a : ℕ) (ev : List Event) :
    (group ev).typed a ↔ ∀ e ∈ ev, e.typed a := by
  induction ev with
  | nil => simp [group, Fields.typed, lowWord]
  | cons e ev ih =>
    cases e <;> simp [group, typed_add, Fields.typed, Event.typed, lowWord, ih]

private lemma widths_add (t : Tree) (f : Fields) :
    (f.addSlot t).widths = StackSkeleton.bump f.widths := by cases f <;> rfl

theorem widths_group (ev : List Event) :
    (group ev).widths = StackSkeleton.gaps (ev.map Event.token) := by
  induction ev with
  | nil => rfl
  | cons e ev ih =>
    cases e with
    | slot t =>
      simp only [group, widths_add, List.map_cons, Event.token, StackSkeleton.gaps_slot, ih]
    | high k =>
      exact congrArg (List.cons 0) ih

/-- The terminal pivot is greater than every label in the last low field. -/
private lemma low_last (a : ℕ) (l : List ℕ) (low : ∀ y ∈ l, y < a) :
    Avoids231 (l ++ [a]) ↔ Avoids231 l := by
  constructor
  · intro h; exact (List.triplewise_append.mp h).1
  · intro h; apply append_separated _ _ h (by simp [Avoids231])
    intro x hx y hy
    simpa only [List.mem_singleton.mp hy] using (low x hx).le

theorem fields_iff (a : ℕ) (f : Fields) (typed : f.typed a) (nd : f.word.Nodup) :
    Avoids231 (f.word ++ [a]) ↔ f.good := by
  induction f with
  | last ss => exact low_last a _ typed
  | next ss h tail ih =>
    obtain ⟨low, high, htail⟩ := typed
    have tailNd := (List.nodup_cons.mp (List.nodup_append.mp nd).2.1).2
    simp only [Fields.word, Fields.good, List.append_assoc, List.cons_append]
    rw [split_high _ _ _ _ low high nd, ih htail tailNd]

/-- A typed decoration stores exactly the high keys and whole low slot trees
needed to reverse the cut. -/
theorem cut_plug (a : ℕ) (d : Decorated) (typed : ∀ e ∈ events d, e.typed a) :
    cut a (plug d) = d := by
  induction d with
  | slot t =>
    cases t with
    | empty => rfl
    | node l k r =>
      have low := typed (.slot (.node l k r)) (by simp [events])
      have hk := low k (by simp [Tree.post])
      simp [plug, cut, Nat.not_lt_of_ge hk.le]
  | high l k r il ir =>
    have hk := typed (.high k) (by simp [events])
    have hl := il (fun e he => typed e (by simp [events, he]))
    have hr := ir (fun e he => typed e (by simp [events, he]))
    simp [plug, cut, show a < k from hk, hl, hr]

/-- In a low subtree the cyclic heap order is the usual order. Its root is
emitted last, so any earlier increasing pair would make a 231 occurrence. -/
theorem low_subtree_iff (a : ℕ) (t : Tree) (heap : t.heap a)
    (low : ∀ x ∈ t.post, x < a) (nd : t.post.Nodup) :
    Avoids231 t.post ↔ t.post.Pairwise (· > ·) := by
  cases t with
  | empty => simp [Tree.post, Avoids231]
  | node l k r =>
    have least : ∀ x ∈ l.post ++ r.post, k < x := by
      intro x hx
      have mem := ((post_perm_inorder l).append (post_perm_inorder r)).mem_iff.mp hx
      have hh := heap.1 x mem
      have hr := low k (by simp [Tree.post])
      have hxlow := low x (List.mem_append_left _ hx)
      unfold Before at hh; omega
    exact least_last _ _ least (List.nodup_append.mp nd).1

private lemma slot_facts (a : ℕ) (t u : Tree) (heap : t.heap a)
    (ok : Avoids231 t.post) (nd : t.post.Nodup) (hm : Event.slot u ∈ events (cut a t)) :
    u.heap a ∧ Avoids231 u.post ∧ u.post.Nodup := by
  induction t with
  | empty =>
    simp [events, cut] at hm
    subst u
    exact ⟨heap, ok, nd⟩
  | node l k r il ir =>
    by_cases high : a < k
    · simp [events, cut, high] at hm
      have okLR := (List.triplewise_append.mp ok).1
      have ndLR := (List.nodup_append.mp nd).1
      rcases hm with hx | hx
      · exact il heap.2.1 (List.triplewise_append.mp okLR).1 (List.nodup_append.mp ndLR).1 hx
      · exact ir heap.2.2 (List.triplewise_append.mp okLR).2.1 (List.nodup_append.mp ndLR).2.1 hx
    · simp [events, cut, high] at hm
      subst u
      exact ⟨heap, ok, nd⟩

theorem low_slot_decreasing (a : ℕ) (t u : Tree) (heap : t.heap a)
    (ok : Avoids231 t.post) (nd : t.post.Nodup)
    (typed : ∀ e ∈ events (cut a t), e.typed a) (slot : Event.slot u ∈ events (cut a t)) :
    u.post.Pairwise (· > ·) := by
  obtain ⟨subheap, avoids, distinct⟩ := slot_facts a t u heap ok nd slot
  exact (low_subtree_iff a u subheap (typed _ slot) distinct).mp avoids

def highsIn (es : List Event) := es.filterMap fun e => match e with
  | .slot _ => none
  | .high k => some k

def highTape (d : Decorated) := highsIn (events d)

/-- Read slots and high keys from the same postorder stream. -/
def readEvents : StackDecorations.Low Unit → List Event → Option (Decorated × List Event)
  | .tip _, .slot t :: es => some (.slot t, es)
  | .tip _, _ => none
  | .fork l r, es => do
    let (dl, es) ← readEvents l es
    let (dr, es) ← readEvents r es
    let .high k :: es := es | none
    return (.high dl k dr, es)

theorem read_events (d : Decorated) (rest : List Event) :
    readEvents (shape d) (events d ++ rest) = some (d, rest) := by
  induction d generalizing rest with
  | slot => rfl
  | high l k r il ir => simp [shape, events, readEvents, List.append_assoc, il, ir]

end StackGroups
