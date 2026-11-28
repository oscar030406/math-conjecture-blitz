import GroupSequencing.BinaryFive
import GroupSequencing.SmallCheck
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Module.Pi
import Mathlib.Data.List.GetD

/-!
# The certificate checker for `𝔽₂⁵`

A vector of `V = Fin 5 → ZMod 2` is coded by the integer `m < 32` whose bits are
its coordinates, so vector addition is bitwise exclusive or (`dec_xor`). A set of
vectors is coded by the bit mask of the codes of its elements.

For each size `n ≤ 15` the certificate lists representatives. Each representative
carries a sequencing of itself and of its complement, and one extension for each
nonzero vector outside it: an invertible matrix, given by the codes of its five
columns, that maps the representative plus the vector to a representative of size
`n + 1`. `Cert.check` checks all of this by computation. `Cert.sound` turns an
accepted certificate into the hypotheses of `BinaryFive.sequenceableByExtensions`.
-/

namespace BinaryFive.Check

open Finset GroupSequencing.Small

/-- The vectors of `𝔽₂⁵`. -/
abbrev V := Fin 5 → ZMod 2

/-! ## Codes of vectors -/

def bit (b : Bool) : ZMod 2 := if b then 1 else 0

/-- The vector with code `m`. -/
def dec (m : ℕ) : V := fun i => bit (m.testBit i)

theorem dec_xor (a b : ℕ) : dec (a ^^^ b) = dec a + dec b := by
  funext i
  simp only [dec, Pi.add_apply, Nat.testBit_xor]
  cases a.testBit i <;> cases b.testBit i <;> decide

theorem dec_zero : dec 0 = 0 := by funext i; simp [dec, bit]

theorem testBit_lt_32 {a i : ℕ} (ha : a < 32) (hi : 5 ≤ i) : a.testBit i = false :=
  Nat.testBit_eq_false_of_lt
    (lt_of_lt_of_le ha (show 32 <= 2 ^ i from Nat.pow_le_pow_right (n := 2) (by norm_num) hi))

theorem dec_injOn {a b : ℕ} (ha : a < 32) (hb : b < 32) (h : dec a = dec b) : a = b := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < 5
  · have := congrFun h ⟨i, hi⟩
    simp only [dec, bit] at this
    cases ha' : a.testBit i <;> cases hb' : b.testBit i <;> simp_all
  · rw [testBit_lt_32 ha (by omega), testBit_lt_32 hb (by omega)]

theorem dec_ne_zero {a : ℕ} (ha : a < 32) (h0 : a ≠ 0) : dec a ≠ 0 :=
  fun h => h0 (dec_injOn ha (by norm_num) (h.trans dec_zero.symm))

theorem dec_surj (v : V) : ∃ m < 32, dec m = v := by
  have hcard : ((range 32).image dec).card = Fintype.card V := by
    rw [card_image_of_injOn fun a ha b hb h => dec_injOn (mem_range.1 ha) (mem_range.1 hb) h]
    simp [Fintype.card_fun, ZMod.card]
  have := eq_univ_of_card _ hcard ▸ mem_univ v
  simpa using this

/-- The codes in the mask `S`. -/
def bits (S : ℕ) : List ℕ := (List.range 32).filter fun m => S.testBit m

/-- The vectors coded by the bits of the mask `S`. -/
def decSet (S : ℕ) : Finset V := ((bits S).map dec).toFinset

theorem mem_decSet {S : ℕ} {v : V} : v ∈ decSet S ↔ ∃ m < 32, S.testBit m ∧ dec m = v := by
  simp [decSet, bits, and_assoc]

/-- The mask of a list of codes below `32` codes exactly its elements. -/
theorem decSet_maskOf {l : List ℕ} (hl : ∀ a ∈ l, a < 32) : decSet (maskOf l) = (l.map dec).toFinset := by
  ext v
  simp only [mem_decSet, testBit_maskOf, List.mem_toFinset, List.mem_map]
  exact ⟨fun ⟨m, _, hm, h⟩ => ⟨m, hm, h⟩, fun ⟨m, hm, h⟩ => ⟨m, hl m hm, hm, h⟩⟩

/-! ## Linear maps given by columns -/

/-- The code of the image of the code `x` under the matrix with column codes `c`. -/
def lin (c : List ℕ) (x : ℕ) : ℕ :=
  (((List.range 5).filter fun i => x.testBit i).map fun i => c.getD i 0).foldr (· ^^^ ·) 0

theorem dec_foldr_xor (l : List ℕ) : dec (l.foldr (· ^^^ ·) 0) = (l.map dec).sum := by
  induction l with
  | nil => simp [dec_zero]
  | cons a l ih => simp [dec_xor, ih]

theorem foldr_xor_lt {l : List ℕ} (h : ∀ a ∈ l, a < 32) : l.foldr (· ^^^ ·) 0 < 32 := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.foldr_cons]
    exact Nat.xor_lt_two_pow (n := 5) (h a (by simp)) (ih fun b hb => h b (by simp [hb]))

theorem lin_lt {c : List ℕ} (hc : ∀ a ∈ c, a < 32) (x : ℕ) : lin c x < 32 := by
  refine foldr_xor_lt fun a ha => ?_
  obtain ⟨i, -, rfl⟩ := List.mem_map.1 ha
  by_cases hi : i < c.length
  · rw [List.getD_eq_getElem _ _ hi]; exact hc _ (List.getElem_mem hi)
  · rw [List.getD_eq_default _ _ (not_lt.1 hi)]; norm_num

/-- The additive map with the columns `c`. -/
def linHom (c : List ℕ) : V →+ V where
  toFun v := ∑ i : Fin 5, v i • dec (c.getD i 0)
  map_zero' := by simp
  map_add' v w := by simp [add_smul, sum_add_distrib]

theorem linHom_dec (c : List ℕ) (x : ℕ) : linHom c (dec x) = dec (lin c x) := by
  have hsmul : ∀ (b : Bool) (y : V), bit b • y = if b then y else 0 := by
    intro b y; cases b <;> simp [bit]
  show ∑ i : Fin 5, bit (x.testBit (i : ℕ)) • dec (c.getD (i : ℕ) 0) = _
  rw [Fin.sum_univ_eq_sum_range (fun i => bit (x.testBit i) • dec (c.getD i 0)) 5]
  simp only [hsmul, ← sum_filter]
  rw [lin, dec_foldr_xor, List.map_map, ← List.sum_toFinset _ (List.nodup_range.filter _)]
  congr 1
  ext i; simp

/-! ## Certificates -/

/-- An extension: the code `b` of the added vector, the index of the target
representative in the next layer, and the five column codes packed in base 64. -/
structure Ext where
  b : ℕ
  target : ℕ
  cols : ℕ

/-- A representative: its mask, packed sequencings of itself and of its
complement, and its extensions. -/
structure Rep where
  set : ℕ
  order : ℕ
  coorder : ℕ
  exts : List Ext

/-- The representatives of each size `0, …, 15`. -/
abbrev Cert := List (List Rep)

/-- The mask of all nonzero codes. -/
def full : ℕ := 2 ^ 32 - 2

/-- The prefix sum of the first `j` codes. -/
def pre (xs : List ℕ) (j : ℕ) : ℕ := (xs.take j).foldr (· ^^^ ·) 0

/-- `xs` lists the codes in the mask `S`, each once, and no proper interval of `xs`
sums to zero: the prefix sums `0, …, L - 1` are distinct, and so are `1, …, L`. -/
def SeqOK (S : ℕ) (xs : List ℕ) : Bool :=
  xs.Nodup && xs.all (· < 32) && maskOf xs == S &&
    ((List.range xs.length).map (pre xs)).Nodup &&
    ((List.range xs.length).map fun j => pre xs (j + 1)).Nodup

/-- The check of one extension of the representative `r`, where `next` is the
next layer of the certificate. -/
def Ext.check (next : List Rep) (r : Rep) (x : Ext) : Bool :=
  let c := unpack 64 6 x.cols
  c.length == 5 && c.all (· < 32) && (List.range 31).all (fun y => lin c (y + 1) != 0) &&
    match next[x.target]? with
    | none => false
    | some r' => maskOf ((x.b :: bits r.set).map (lin c)) == r'.set

/-- The check of one representative of layer `n`, where `next` is layer `n + 1`. -/
def Rep.check (next : List Rep) (n : ℕ) (r : Rep) : Bool :=
  r.set &&& full == r.set && SeqOK r.set (unpack 64 32 r.order) &&
    SeqOK (full ^^^ r.set) (unpack 64 32 r.coorder) &&
    (decide (15 ≤ n) || (List.range 32).all fun b =>
      b == 0 || r.set.testBit b ||
        match r.exts.find? (·.b == b) with
        | none => false
        | some x => x.check next r)

/-- Every representative of the layers `ls`, numbered from `n`, passes its check. -/
def layersOK : ℕ → List (List Rep) → Bool
  | _, [] => true
  | n, [l] => l.all (Rep.check [] n)
  | n, l :: l' :: ls => l.all (Rep.check l' n) && layersOK (n + 1) (l' :: ls)

/-- A certificate is accepted when layer `0` holds the empty set and every
representative passes its check. -/
def Cert.check (cert : Cert) : Bool :=
  (cert.headD []).any (·.set == 0) && layersOK 0 cert

/-! ## Soundness -/

theorem layersOK_spec : ∀ (n : ℕ) (ls : List (List Rep)), layersOK n ls = true →
    ∀ i, ∀ r ∈ ls.getD i [], r.check (ls.getD (i + 1) []) (n + i) = true
  | _, [], _, i, r, hr => by simp at hr
  | n, [l], h, i, r, hr => by
    cases i with
    | zero => simp only [layersOK, List.all_eq_true] at h; simpa using h r (by simpa using hr)
    | succ i => simp at hr
  | n, l :: l' :: ls, h, i, r, hr => by
    simp only [layersOK, Bool.and_eq_true, List.all_eq_true] at h
    cases i with
    | zero => simpa using h.1 r (by simpa using hr)
    | succ i =>
      have := layersOK_spec (n + 1) (l' :: ls) h.2 i r (by simpa using hr)
      simpa [show n + (i + 1) = n + 1 + i by omega] using this

theorem foldr_xor_init (l : List ℕ) (z : ℕ) : l.foldr (· ^^^ ·) z = l.foldr (· ^^^ ·) 0 ^^^ z := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.foldr_cons, ih, Nat.xor_assoc]

theorem pre_add (xs : List ℕ) (i n : ℕ) :
    pre xs (i + n) = pre xs i ^^^ ((xs.drop i).take n).foldr (· ^^^ ·) 0 := by
  rw [pre, pre, List.take_add, List.foldr_append, foldr_xor_init]

/-- A list accepted by `SeqOK` has no proper interval with sum zero. -/
theorem goodOrder_of_seqOK {S : ℕ} {xs : List ℕ} (h : SeqOK S xs = true) :
    GoodOrder (xs.map dec) := by
  simp only [SeqOK, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨⟨⟨-, hlt⟩, -⟩, hnd1⟩, hnd2⟩ := h
  intro i n hn hend hproper
  simp only [List.length_map] at hend hproper
  rw [← List.map_drop, ← List.map_take, ← dec_foldr_xor]
  intro h0
  have hseg : ∀ a ∈ (xs.drop i).take n, a < 32 := fun a ha =>
    hlt a ((List.take_sublist _ _).trans (List.drop_sublist _ _) |>.subset ha)
  have hz := dec_injOn (foldr_xor_lt hseg) (by norm_num) (h0.trans dec_zero.symm)
  have hp : pre xs (i + n) = pre xs i := by rw [pre_add, hz, Nat.xor_zero]
  rcases Nat.lt_or_eq_of_le hend with hlt' | heq
  · have := List.inj_on_of_nodup_map hnd1 (List.mem_range.2 hlt') (List.mem_range.2 (by omega)) hp
    omega
  · have := List.inj_on_of_nodup_map hnd2 (x := i + n - 1) (y := i - 1)
      (List.mem_range.2 (by omega)) (List.mem_range.2 (by omega))
      (by rw [show i + n - 1 + 1 = i + n by omega, show i - 1 + 1 = i by omega]; exact hp)
    omega

theorem sequenceable_of_seqOK {S : ℕ} {xs : List ℕ} (h : SeqOK S xs = true) :
    Sequenceable (decSet S) := by
  have hgood := goodOrder_of_seqOK h
  simp only [SeqOK, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨⟨⟨hnd, hlt⟩, rfl⟩, -⟩, -⟩ := h
  exact ⟨xs.map dec, hnd.map_on fun a ha b hb => dec_injOn (hlt a ha) (hlt b hb),
    (decSet_maskOf hlt).symm, hgood⟩

theorem decSet_full : decSet full = univ.erase 0 := by
  have hbit : ∀ m < 32, full.testBit m = decide (m ≠ 0) := by decide
  ext v
  simp only [mem_decSet, mem_erase, mem_univ, and_true]
  constructor
  · rintro ⟨m, hm, hf, rfl⟩
    exact dec_ne_zero hm (by simpa [hbit m hm] using hf)
  · intro hv
    obtain ⟨m, hm, rfl⟩ := dec_surj v
    exact ⟨m, hm, by rw [hbit m hm]; exact decide_eq_true fun h => hv (by rw [h, dec_zero]), rfl⟩

theorem decSet_compl {S : ℕ} (hS : S &&& full = S) :
    decSet (full ^^^ S) = univ.erase 0 \ decSet S := by
  have hsub : ∀ m, S.testBit m = true → full.testBit m = true := fun m h => by
    rw [← hS, Nat.testBit_land] at h
    simp only [Bool.and_eq_true] at h
    exact h.2
  rw [← decSet_full]
  ext v
  simp only [mem_decSet, mem_sdiff, Nat.testBit_xor]
  constructor
  · rintro ⟨m, hm, hx, rfl⟩
    refine ⟨⟨m, hm, ?_, rfl⟩, fun ⟨m', hm', hs, he⟩ => ?_⟩
    · cases hf : full.testBit m
      · rw [hf, Bool.false_xor] at hx
        simpa [hf] using hsub m hx
      · rfl
    · obtain rfl := dec_injOn hm' hm he
      simp [hsub _ hs, hs] at hx
  · rintro ⟨⟨m, hm, hf, rfl⟩, hnot⟩
    refine ⟨m, hm, ?_, rfl⟩
    have : S.testBit m = false := by
      by_contra h; exact hnot ⟨m, hm, by simpa using h, rfl⟩
    simp [hf, this]

/-- The matrix of an accepted extension is invertible. -/
theorem linHom_injective {c : List ℕ} (hc : ∀ a ∈ c, a < 32)
    (hinv : ∀ y < 31, lin c (y + 1) ≠ 0) : Function.Injective (linHom c) := by
  refine (injective_iff_map_eq_zero _).2 fun v hv => ?_
  obtain ⟨m, hm, rfl⟩ := dec_surj v
  rw [linHom_dec] at hv
  have h0 := dec_injOn (lin_lt hc m) (by norm_num) (hv.trans dec_zero.symm)
  by_cases hm0 : m = 0
  · rw [hm0, dec_zero]
  · exact absurd (by rwa [show m = m - 1 + 1 by omega] at h0) (hinv (m - 1) (by omega))

/-- An accepted certificate satisfies the hypotheses of `sequenceableByExtensions`. -/
theorem sequenceable_of_check {cert : Cert} (h : cert.check = true) :
    ∀ A : Finset V, 0 ∉ A → Sequenceable A := by
  simp only [Cert.check, Bool.and_eq_true, List.any_eq_true, beq_iff_eq] at h
  obtain ⟨⟨r0, hr0, hr0set⟩, hreps⟩ := h
  replace hr0 : r0 ∈ cert.getD 0 [] := by cases cert <;> simpa using hr0
  have hrep : ∀ n, ∀ r ∈ cert.getD n [], r.check (cert.getD (n + 1) []) n = true :=
    fun n r hr => by simpa using layersOK_spec 0 cert hreps n r hr
  let R : ℕ → Finset V → Prop := fun n B => ∃ r ∈ cert.getD n [], B = decSet r.set
  intro A hA
  refine sequenceableByExtensions (univ.erase 0) 15 R ?_ ?_ ⟨r0, hr0, by simp [hr0set, decSet, bits]⟩
    ?_ ?_ A fun a ha => mem_erase.2 ⟨fun h => hA (h ▸ ha), mem_univ a⟩
  · simp [card_erase_of_mem, Fintype.card_fun, ZMod.card]
  · intro e; ext v
    simp only [mem_image, mem_erase, mem_univ, and_true]
    exact ⟨fun ⟨w, hw, he⟩ => he ▸ (e.map_ne_zero_iff).2 hw,
      fun hv => ⟨e.symm v, (e.symm.map_ne_zero_iff).2 hv, e.apply_symm_apply v⟩⟩
  · rintro n hn B ⟨r, hr, rfl⟩ b hb hbB
    have hc := hrep n r hr
    simp only [Rep.check, Bool.and_eq_true, beq_iff_eq, Bool.or_eq_true, decide_eq_true_eq,
      List.all_eq_true, List.mem_range] at hc
    obtain ⟨m, hm, rfl⟩ := dec_surj b
    have hm0 : m ≠ 0 := fun h => (mem_erase.1 hb).1 (h ▸ dec_zero)
    have hmS : r.set.testBit m = false := by
      by_contra h'; exact hbB (mem_decSet.2 ⟨m, hm, by simpa using h', rfl⟩)
    have hext := (hc.2.resolve_left (by omega)) m hm
    simp only [hm0, hmS, beq_iff_eq, false_or, Bool.false_eq_true] at hext
    split at hext
    · simp at hext
    rename_i x hx
    have hxb : x.b = m := by simpa using List.find?_some hx
    simp only [Ext.check, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, List.mem_range,
      bne_iff_ne, ne_eq] at hext
    obtain ⟨⟨⟨-, hc32⟩, hinv⟩, himg⟩ := hext
    split at himg
    · simp at himg
    rename_i r' hr'
    set c := unpack 64 6 x.cols
    have hc : ∀ a ∈ c, a < 32 := fun a ha => of_decide_eq_true (hc32 a ha)
    have hinj := linHom_injective hc hinv
    let e : V ≃+ V := AddEquiv.ofBijective (linHom c) ⟨hinj, Finite.injective_iff_surjective.1 hinj⟩
    refine ⟨e, r', List.mem_of_getElem? hr', ?_⟩
    rw [← (beq_iff_eq.1 himg), decSet_maskOf fun a ha => by
      obtain ⟨y, -, rfl⟩ := List.mem_map.1 ha; exact lin_lt hc y]
    ext v
    simp only [mem_image, mem_insert, decSet, List.mem_toFinset, List.mem_map, hxb, e,
      AddEquiv.ofBijective_apply, List.mem_cons]
    constructor
    · rintro ⟨w, hw, rfl⟩
      rcases hw with rfl | ⟨y, hy, rfl⟩
      · exact ⟨_, ⟨m, Or.inl rfl, rfl⟩, (linHom_dec c m).symm⟩
      · exact ⟨_, ⟨y, Or.inr hy, rfl⟩, (linHom_dec c y).symm⟩
    · rintro ⟨_, ⟨y, hy, rfl⟩, rfl⟩
      rcases hy with rfl | hy
      · exact ⟨dec y, Or.inl rfl, linHom_dec c y⟩
      · exact ⟨dec y, Or.inr ⟨y, hy, rfl⟩, linHom_dec c y⟩
  · rintro n B ⟨r, hr, rfl⟩
    have hc := hrep n r hr
    simp only [Rep.check, Bool.and_eq_true, beq_iff_eq] at hc
    obtain ⟨⟨⟨hS, hord⟩, hco⟩, -⟩ := hc
    exact ⟨sequenceable_of_seqOK hord, decSet_compl hS ▸ sequenceable_of_seqOK hco⟩

end BinaryFive.Check
