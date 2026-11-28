import GroupSequencing.SmallStatement
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.List.Lemmas
import Mathlib.Data.Nat.Bitwise
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Module.BigOperators

/-!
# The certificate checker for small sets

The elements of a set with `k` elements get the labels `0, …, k-1`.
A *row* is a bit mask `r < 2 ^ k`. It records the relation that the elements
whose labels are bits of `r` sum to `0`. A *state* is a set of rows, stored as
the bit mask `K` that has bit `r` for each row `r`.

`Claim k K` says that every labelling by distinct nonzero elements that
satisfies the rows of `K` gives a sequenceable set. A certificate is a table
of states. `Table.claim` proves `Claim` for every state of a table that
`Table.check` accepts.
-/

namespace GroupSequencing.Small

open Finset

/-! ## Bit masks and packed lists -/

/-- The mask with the bits in `l`. -/
def maskOf (l : List ℕ) : ℕ := l.foldr (fun a m => m ||| 2 ^ a) 0

theorem testBit_maskOf (l : List ℕ) (j : ℕ) : (maskOf l).testBit j ↔ j ∈ l := by
  induction l with
  | nil => simp [maskOf]
  | cons a l ih =>
    simp only [maskOf, List.foldr_cons] at ih ⊢
    rw [Nat.testBit_or, Nat.testBit_two_pow, Bool.or_eq_true, ih, decide_eq_true_eq,
      List.mem_cons, eq_comm, or_comm]

/-- The digits of `n` in base `b`, each stored plus one. -/
def unpack (b : ℕ) : ℕ → ℕ → List ℕ
  | 0, _ => []
  | f + 1, n => if n = 0 then [] else (n % b - 1) :: unpack b f (n / b)

/-- A permutation of the labels `0, …, k-1`, as the list of images. -/
def IsPerm (k : ℕ) (π : List ℕ) : Bool := π.length == k && π.Nodup && π.all (· < k)

/-- The image of the mask `r` under the relabelling `π`. -/
def relabel (k : ℕ) (π : List ℕ) (r : ℕ) : ℕ :=
  maskOf (((List.range k).filter fun i => r.testBit i).map fun i => π.getD i 0)

/-! ## Relations in a group -/

/-- The sum of the elements whose labels are bits of `m`. -/
def maskSum {G : Type} [AddCommGroup G] (k : ℕ) (x : ℕ → G) (m : ℕ) : G :=
  ∑ i ∈ (range k).filter (fun i => m.testBit i), x i

/-- Distinct nonzero elements on the labels. -/
structure Labelling {G : Type} [AddCommGroup G] (k : ℕ) (x : ℕ → G) : Prop where
  inj : Set.InjOn x (range k)
  ne_zero : ∀ i < k, x i ≠ 0

/-- Every labelling that satisfies the rows of `K` gives a sequenceable set. -/
def Claim (k K : ℕ) : Prop :=
  ∀ (G : Type) [AddCommGroup G] [DecidableEq G] (x : ℕ → G), Labelling k x →
    (∀ r, K.testBit r → maskSum k x r = 0) → BinaryFive.Sequenceable ((range k).image x)

/-- `a` is the mask of one label. -/
def IsBit (k a : ℕ) : Bool := a == 2 ^ a.log2 && a.log2 < k

/-- The vector of `I` minus the vector of `old` is `±eᵢ` or `eᵢ - eⱼ`. Here `u`
holds the labels of `I` outside `old`, and `v` the labels of `old` outside `I`. -/
def Cuts (k I old : ℕ) : Bool :=
  let u := I ^^^ (I &&& old)
  let v := old ^^^ (old &&& I)
  (IsBit k u && (v == 0 || IsBit k v)) || (u == 0 && IsBit k v)

/-- The coefficient of label `i` in an integer combination of rows. -/
def coeff (terms : List (ℤ × ℕ)) (i : ℕ) : ℤ :=
  (terms.map fun t => if t.2.testBit i then t.1 else 0).sum

/-- An integer combination of rows that equals `±eᵢ` or `eᵢ - eⱼ`. -/
def Contradicts (k : ℕ) (terms : List (ℤ × ℕ)) : Bool :=
  match (List.range k).filter (fun i => coeff terms i != 0) with
  | [i] => (coeff terms i).natAbs == 1
  | [i, j] => (coeff terms i).natAbs == 1 && coeff terms i + coeff terms j == 0
  | _ => false

/-! ## Certificates -/

/-- What a state of the certificate does. -/
inductive Step
  /-- An integer combination of rows gives a contradiction. -/
  | combo (terms : List (ℤ × ℕ))
  /-- An ordering, packed in base 8. For the interval of start `i` and length `n`,
  digit `i * k + n` of `hints` in base 32 is `0` or one plus the index of a row
  that excludes it. Each interval with hint `0` has an entry in `branches`: the
  interval mask and a packed relabelling. -/
  | order (σ hints : ℕ) (branches : List (ℕ × ℕ))

/-- A state: its mask, its rows packed in base `2 ^ k`, and its step. -/
structure Entry where
  key : ℕ
  rows : ℕ
  step : Step

/-- A binary search tree of entries, ordered by key. -/
inductive Table
  | leaf
  | node (l : Table) (e : Entry) (r : Table)

namespace Table

def find? : Table → ℕ → Option Entry
  | leaf, _ => none
  | node l e r, K => if K < e.key then l.find? K else if e.key < K then r.find? K else some e

def all (p : Entry → Bool) : Table → Bool
  | leaf => true
  | node l e r => l.all p && p e && r.all p

end Table

/-- The rows of an entry. -/
def Entry.rowList (k : ℕ) (e : Entry) : List ℕ := unpack (2 ^ k) 20 e.rows

/-- The intervals that an ordering must examine: start `i`, length `n`. -/
def Proper (k i n : ℕ) : Prop := 0 < n ∧ i + n ≤ k ∧ n < k

instance (k i n : ℕ) : Decidable (Proper k i n) := by unfold Proper; infer_instance

/-- The child state of interval `I`, if the certificate gives one. -/
def child (k : ℕ) (t : Table) (e : Entry) (I : ℕ) (branches : List (ℕ × ℕ)) : Bool :=
  match branches.lookup I with
  | none => false
  | some p =>
    let π := unpack 8 20 p
    IsPerm k π &&
      match t.find? (maskOf ((I :: e.rowList k).map (relabel k π))) with
      | none => false
      | some c => (c.rowList k).length == (e.rowList k).length + 1

/-- The check of one state. -/
def Entry.check (k : ℕ) (t : Table) (e : Entry) : Bool :=
  maskOf (e.rowList k) == e.key && (e.rowList k).all (· < 2 ^ k) &&
    (e.rowList k).length ≤ 200 &&
    match e.step with
    | .combo terms => terms.all (fun t => e.key.testBit t.2) && Contradicts k terms
    | .order p hints branches =>
      let σ := unpack 8 20 p
      IsPerm k σ && (List.range k).all fun i => (List.range k).all fun n =>
        !decide (Proper k i n) ||
          let I := maskOf ((σ.drop i).take n)
          let h := hints / 32 ^ (i * k + n) % 32
          if h = 0 then child k t e I branches
          else decide (h - 1 < (e.rowList k).length) && Cuts k I ((e.rowList k).getD (h - 1) 0)

/-- A certificate is accepted when every state passes its check. -/
def Table.check (k : ℕ) (t : Table) : Bool := t.all (Entry.check k t)


/-! ## Soundness -/

section Sound

variable {G : Type} [AddCommGroup G] {k : ℕ} {x : ℕ → G}

theorem maskSum_eq_sum (m : ℕ) :
    maskSum k x m = ∑ i ∈ range k, if m.testBit i then x i else 0 := by
  simp [maskSum, sum_filter]

theorem maskSum_two_pow {i : ℕ} (hi : i < k) : maskSum k x (2 ^ i) = x i := by
  rw [maskSum_eq_sum, sum_eq_single i (fun j _ hj => by simp [Nat.testBit_two_pow, Ne.symm hj])
    (fun h => absurd (mem_range.2 hi) h)]
  simp [Nat.testBit_two_pow]

/-- Split the labels of `m` into those in `c` and the others. -/
theorem maskSum_split (m c : ℕ) :
    maskSum k x m = maskSum k x (m &&& c) + maskSum k x (m ^^^ (m &&& c)) := by
  simp only [maskSum_eq_sum, ← sum_add_distrib, Nat.testBit_land, Nat.testBit_xor]
  refine sum_congr rfl fun i _ => ?_
  cases m.testBit i <;> cases c.testBit i <;> simp

theorem isBit_spec {a : ℕ} (h : IsBit k a = true) : ∃ i < k, a = 2 ^ i := by
  simp only [IsBit, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at h
  exact ⟨_, h.2, h.1⟩

/-- An interval that `Cuts` against a row with sum `0` has a nonzero sum. -/
theorem maskSum_ne_zero_of_cuts {I old : ℕ} (hx : Labelling k x) (hc : Cuts k I old = true)
    (hold : maskSum k x old = 0) : maskSum k x I ≠ 0 := by
  have hI := maskSum_split (k := k) (x := x) I old
  have hO := maskSum_split (k := k) (x := x) old I
  rw [Nat.land_comm old I, hold] at hO
  have key : maskSum k x I =
      maskSum k x (I ^^^ (I &&& old)) - maskSum k x (old ^^^ (I &&& old)) := by
    rw [hI]; rw [eq_neg_of_add_eq_zero_left hO.symm]; abel
  simp only [Cuts, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hc
  rw [key]
  rcases hc with ⟨hu, hv | hv⟩ | ⟨hu, hv⟩
  · obtain ⟨i, hi, hu⟩ := isBit_spec hu
    rw [Nat.land_comm old I] at hv
    rw [hu, hv, maskSum_two_pow hi, maskSum, Finset.filter_false_of_mem (by simp)]
    simpa using hx.ne_zero i hi
  · obtain ⟨i, hi, hu⟩ := isBit_spec hu
    obtain ⟨j, hj, hv⟩ := isBit_spec hv
    rw [Nat.land_comm old I] at hv
    have hij : i ≠ j := by
      rintro rfl
      have h1 := congrArg (Nat.testBit · i) hu
      have h2 := congrArg (Nat.testBit · i) hv
      simp only [Nat.testBit_xor, Nat.testBit_land, Nat.testBit_two_pow_self] at h1 h2
      cases hI' : I.testBit i <;> cases hO' : old.testBit i <;> simp_all
    rw [hu, hv, maskSum_two_pow hi, maskSum_two_pow hj, sub_ne_zero]
    exact fun h => hij (hx.inj (mem_coe.2 (mem_range.2 hi)) (mem_coe.2 (mem_range.2 hj)) h)
  · obtain ⟨j, hj, hv⟩ := isBit_spec hv
    rw [Nat.land_comm old I] at hv
    rw [hu, hv, maskSum_two_pow hj, maskSum, Finset.filter_false_of_mem (by simp)]
    simpa using hx.ne_zero j hj

theorem combo_sum (terms : List (ℤ × ℕ)) :
    (terms.map fun t => t.1 • maskSum k x t.2).sum = ∑ i ∈ range k, coeff terms i • x i := by
  induction terms with
  | nil => simp [coeff]
  | cons t rest ih =>
    have ht : t.1 • maskSum k x t.2 = ∑ i ∈ range k, (if t.2.testBit i then t.1 else 0) • x i := by
      rw [maskSum_eq_sum, smul_sum]
      exact sum_congr rfl fun i _ => by split_ifs <;> simp
    rw [List.map_cons, List.sum_cons, ih, ht, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by simp [coeff, add_smul]

/-- A combination that `Contradicts` cannot have all its rows with sum `0`. -/
theorem false_of_contradicts {terms : List (ℤ × ℕ)} (hx : Labelling k x)
    (hc : Contradicts k terms = true) (hzero : ∀ t ∈ terms, maskSum k x t.2 = 0) : False := by
  have hsum : ∑ i ∈ range k, coeff terms i • x i = 0 := by
    rw [← combo_sum]
    exact List.sum_eq_zero (by simp only [List.mem_map]; rintro _ ⟨t, ht, rfl⟩; rw [hzero t ht, smul_zero])
  have mem : ∀ j, j ∈ (List.range k).filter (fun i => coeff terms i != 0) ↔ j < k ∧ coeff terms j ≠ 0 := by
    simp
  have unit : ∀ c : ℤ, c.natAbs = 1 → ∀ g : G, c • g = 0 → g = 0 := by
    intro c hc g h
    rcases Int.natAbs_eq c with h' | h' <;> rw [hc] at h' <;> subst h' <;> simpa using h
  unfold Contradicts at hc
  split at hc
  · rename_i i hf
    have hi := (mem i).1 (by rw [hf]; simp)
    rw [sum_eq_single i (fun j hj hji => by
      by_contra h
      have hj' := (mem j).2 ⟨mem_range.1 hj, fun h' => h (by simp [h'])⟩
      rw [hf] at hj'
      exact hji (by simpa using hj'))
      (fun h => absurd (mem_range.2 hi.1) h)] at hsum
    exact hx.ne_zero i hi.1 (unit _ (by simpa using hc) _ hsum)
  · rename_i i j hf
    simp only [Bool.and_eq_true, beq_iff_eq] at hc
    have hi := (mem i).1 (by rw [hf]; simp)
    have hj := (mem j).1 (by rw [hf]; simp)
    have hij : i ≠ j := by
      have := (List.nodup_range.filter _ : ((List.range k).filter fun i => coeff terms i != 0).Nodup)
      rw [hf] at this; simpa using this
    rw [sum_eq_add i j hij (fun l hl hne => by
      by_contra h
      have := (mem l).2 ⟨mem_range.1 hl, fun h' => h (by simp [h'])⟩
      rw [hf] at this; simp at this; tauto)
      (fun h => absurd (mem_range.2 hi.1) h) (fun h => absurd (mem_range.2 hj.1) h)] at hsum
    have hcj : coeff terms j = -coeff terms i := by linarith [hc.2]
    rw [hcj, neg_smul, ← sub_eq_add_neg, ← smul_sub] at hsum
    exact hij (hx.inj (mem_coe.2 (mem_range.2 hi.1)) (mem_coe.2 (mem_range.2 hj.1))
      (sub_eq_zero.1 (unit _ hc.1 _ hsum)))
  · simp at hc

/-- The sum over a list of distinct labels is the sum of its mask. -/
theorem maskSum_maskOf {l : List ℕ} (hl : l.Nodup) (hk : ∀ a ∈ l, a < k) :
    maskSum k x (maskOf l) = (l.map x).sum := by
  have : (range k).filter (fun i => (maskOf l).testBit i) = l.toFinset := by
    ext j; simp only [mem_filter, mem_range, testBit_maskOf, List.mem_toFinset]
    exact ⟨fun h => h.2, fun h => ⟨hk j h, h⟩⟩
  rw [maskSum, this, List.sum_toFinset _ hl]

/-! ### Relabellings -/

theorem isPerm_spec {π : List ℕ} (h : IsPerm k π = true) :
    π.length = k ∧ π.Nodup ∧ π.toFinset = range k := by
  simp only [IsPerm, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨hlen, hnd⟩, hlt⟩ := h
  refine ⟨hlen, hnd, eq_of_subset_of_card_le (fun a ha => ?_) ?_⟩
  · simpa using hlt a (List.mem_toFinset.1 ha)
  · rw [List.toFinset_card_of_nodup hnd, hlen, card_range]

/-- The labelling after the relabelling `π`: label `π i` gets the element of label `i`. -/
def relabelled (π : List ℕ) (x : ℕ → G) : ℕ → G := fun j => x (π.idxOf j)

theorem isPerm_getD {π : List ℕ} (hπ : IsPerm k π = true) {i : ℕ} (hi : i < k) :
    π.getD i 0 < k ∧ π.idxOf (π.getD i 0) = i := by
  obtain ⟨hlen, hnd, hfin⟩ := isPerm_spec hπ
  have hi' : i < π.length := hlen ▸ hi
  rw [List.getD_eq_getElem _ _ hi']
  refine ⟨mem_range.1 (hfin ▸ List.mem_toFinset.2 (List.getElem_mem hi')), hnd.idxOf_getElem i hi'⟩

theorem isPerm_idxOf {π : List ℕ} (hπ : IsPerm k π = true) {j : ℕ} (hj : j < k) :
    π.idxOf j < k ∧ π.getD (π.idxOf j) 0 = j := by
  obtain ⟨hlen, -, hfin⟩ := isPerm_spec hπ
  have hmem : j ∈ π := List.mem_toFinset.1 (hfin ▸ mem_range.2 hj)
  have hlt : π.idxOf j < π.length := List.idxOf_lt_length_of_mem hmem
  exact ⟨hlen ▸ hlt, by rw [List.getD_eq_getElem _ _ hlt, List.getElem_idxOf]⟩

theorem labelling_relabelled {π : List ℕ} (hπ : IsPerm k π = true) (hx : Labelling k x) :
    Labelling k (relabelled π x) where
  inj a ha b hb h := by
    have ha' := isPerm_idxOf hπ (mem_range.1 ha); have hb' := isPerm_idxOf hπ (mem_range.1 hb)
    rw [← ha'.2, ← hb'.2, hx.inj (mem_range.2 ha'.1) (mem_range.2 hb'.1) h]
  ne_zero j hj := hx.ne_zero _ (isPerm_idxOf hπ hj).1

theorem image_relabelled [DecidableEq G] {π : List ℕ} (hπ : IsPerm k π = true) :
    (range k).image (relabelled π x) = (range k).image x := by
  ext g; simp only [mem_image, mem_range, relabelled]
  constructor
  · rintro ⟨j, hj, rfl⟩; exact ⟨_, (isPerm_idxOf hπ hj).1, rfl⟩
  · rintro ⟨i, hi, rfl⟩; exact ⟨_, (isPerm_getD hπ hi).1, by rw [(isPerm_getD hπ hi).2]⟩

theorem maskSum_relabel {π : List ℕ} (hπ : IsPerm k π = true) (r : ℕ) :
    maskSum k (relabelled π x) (relabel k π r) = maskSum k x r := by
  have hbit : ∀ j, (relabel k π r).testBit j ↔ ∃ i, (i < k ∧ r.testBit i) ∧ π.getD i 0 = j := by
    intro j; simp [relabel, testBit_maskOf]
  have hset : (range k).filter (fun j => (relabel k π r).testBit j) =
      ((range k).filter fun i => r.testBit i).image fun i => π.getD i 0 := by
    ext j
    rw [Finset.mem_filter, Finset.mem_image, hbit]
    simp only [Finset.mem_filter, Finset.mem_range]
    constructor
    · rintro ⟨-, h⟩; exact h
    · rintro ⟨i, ⟨hi, hr⟩, rfl⟩; exact ⟨(isPerm_getD hπ hi).1, i, ⟨hi, hr⟩, rfl⟩
  rw [maskSum, hset, sum_image fun a ha b hb h => by
    rw [← (isPerm_getD hπ (mem_range.1 (mem_filter.1 ha).1)).2, h,
      (isPerm_getD hπ (mem_range.1 (mem_filter.1 hb).1)).2]]
  exact sum_congr rfl fun i hi => by
    simp only [relabelled, (isPerm_getD hπ (mem_range.1 (mem_filter.1 hi).1)).2]

end Sound

/-! ### Tables -/

namespace Table

def toList : Table → List Entry
  | leaf => []
  | node l e r => l.toList ++ e :: r.toList

theorem all_iff {p : Entry → Bool} {t : Table} : t.all p = true ↔ ∀ e ∈ t.toList, p e = true := by
  induction t with
  | leaf => simp [all, toList]
  | node l e r ihl ihr => simp [all, toList, ihl, ihr, or_imp, forall_and, and_assoc]

theorem find?_spec {t : Table} {K : ℕ} {e : Entry} (h : t.find? K = some e) :
    e ∈ t.toList ∧ e.key = K := by
  induction t with
  | leaf => simp [find?] at h
  | node l e' r ihl ihr =>
    simp only [find?] at h
    split_ifs at h with h1 h2
    · exact ⟨by simp [toList, (ihl h).1], (ihl h).2⟩
    · exact ⟨by simp [toList, (ihr h).1], (ihr h).2⟩
    · cases h; exact ⟨by simp [toList], by omega⟩

end Table

/-- Soundness: every state of an accepted table satisfies `Claim`. -/
theorem Table.claim {k : ℕ} {t : Table} (h : t.check k = true) {K : ℕ} {e : Entry}
    (hf : t.find? K = some e) : Claim k K := by
  have hcheck : ∀ c ∈ t.toList, c.check k t = true := Table.all_iff.1 h
  suffices h : ∀ d K e, t.find? K = some e → 200 - (e.rowList k).length = d → Claim k K by
    exact h _ K e hf rfl
  intro d
  induction d using Nat.strong_induction_on with
  | _ d ih =>
  intro K e hf hd G _ _ x hx hrows
  obtain ⟨hmem, rfl⟩ := Table.find?_spec hf
  have hc := hcheck e hmem
  simp only [Entry.check, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true] at hc
  obtain ⟨⟨⟨hmask, hlt⟩, hlen⟩, hstep⟩ := hc
  have hz : ∀ r ∈ e.rowList k, maskSum k x r = 0 := fun r hr =>
    hrows r (by rw [← hmask, testBit_maskOf]; exact hr)
  split at hstep
  · -- An integer combination of rows contradicts the labelling.
    simp only [Bool.and_eq_true, List.all_eq_true] at hstep
    exact (false_of_contradicts hx hstep.2 fun t ht => hrows _ (hstep.1 t ht)).elim
  · -- An ordering: some interval has sum `0`, or the ordering is a sequencing.
    rename_i p hints branches _
    simp only [Bool.and_eq_true, List.all_eq_true, List.mem_range, Bool.or_eq_true,
      Bool.not_eq_true', decide_eq_false_iff_not] at hstep
    obtain ⟨hσ, hint⟩ := hstep
    obtain ⟨hσlen, hσnd, hσfin⟩ := isPerm_spec hσ
    set σ := unpack 8 20 p
    have hσk : ∀ a ∈ σ, a < k := fun a ha => mem_range.1 (hσfin ▸ List.mem_toFinset.2 ha)
    by_cases hzero : ∃ i n, Proper k i n ∧ maskSum k x (maskOf ((σ.drop i).take n)) = 0
    · obtain ⟨i, n, hp, h0⟩ := hzero
      have hcase := (hint i (by unfold Proper at hp; omega) n hp.2.2).resolve_left (not_not.2 hp)
      split_ifs at hcase with hh
      · simp only [child] at hcase
        have hchild := hcase
        split at hchild
        · simp at hchild
        rename_i q _
        simp only [Bool.and_eq_true] at hchild
        obtain ⟨hπ, hfind⟩ := hchild
        split at hfind
        · simp at hfind
        rename_i c hc
        have hclen : (c.rowList k).length = (e.rowList k).length + 1 := by simpa using hfind
        have hcmem := (Table.find?_spec hc).1
        have hc200 : (c.rowList k).length ≤ 200 := by
          have := hcheck c hcmem
          simp only [Entry.check, Bool.and_eq_true, decide_eq_true_eq] at this
          exact this.1.2
        have hclaim := ih _ (by omega) _ c hc rfl
        rw [← image_relabelled hπ]
        refine hclaim _ _ (labelling_relabelled hπ hx) fun r' hr' => ?_
        rw [testBit_maskOf] at hr'
        obtain ⟨r, hr, rfl⟩ := List.mem_map.1 hr'
        rw [maskSum_relabel hπ]
        rcases List.mem_cons.1 hr with rfl | hr
        · exact h0
        · exact hz r hr
      · simp only [Bool.and_eq_true, decide_eq_true_eq] at hcase
        have hold : (e.rowList k).getD (hints / 32 ^ (i * k + n) % 32 - 1) 0 ∈ e.rowList k := by
          rw [List.getD_eq_getElem _ _ hcase.1]; exact List.getElem_mem _
        exact absurd h0 (maskSum_ne_zero_of_cuts hx hcase.2 (hz _ hold))
    · push Not at hzero
      refine ⟨σ.map x, hσnd.map_on fun a ha b hb hab =>
        hx.inj (mem_range.2 (hσk a ha)) (mem_range.2 (hσk b hb)) hab, ?_, ?_⟩
      · rw [← hσfin]; ext g; simp
      · intro i n hn hend hproper
        simp only [List.length_map, hσlen] at hend hproper
        have hseg := ((List.take_sublist n _).trans (List.drop_sublist i σ))
        rw [← List.map_drop, ← List.map_take, ← maskSum_maskOf (hseg.nodup hσnd)
          fun a ha => hσk a (hseg.subset ha)]
        exact hzero i n ⟨hn, hend, hproper⟩

/-- The root state holds only the empty row, so its claim covers every labelling. -/
theorem Claim.root {k : ℕ} (h : Claim k 1) {G : Type} [AddCommGroup G] [DecidableEq G]
    {x : ℕ → G} (hx : Labelling k x) : BinaryFive.Sequenceable ((range k).image x) :=
  h _ x hx fun r hr => by
    rw [show (1 : ℕ) = 2 ^ 0 from rfl, Nat.testBit_two_pow, decide_eq_true_eq] at hr
    subst hr; simp [maskSum]

end GroupSequencing.Small
