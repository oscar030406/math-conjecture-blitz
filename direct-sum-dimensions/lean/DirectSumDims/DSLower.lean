import DirectSumDims.Statements
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Option
import Mathlib.Tactic.DeriveFintype
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# The DS dimension of a product can be close to `2a + b`

Every set `K` of `φ` indices has a private colour `c K`. The class `cls c φ` consists of the
colourings `t` of the indices in which no `K` is completely coloured by `c K`, together with a
follower `x i ∈ {t i, t i + 1}` of every colour and a base point. The follower makes the pairs
`(t i, x i)` a cycle, which bounds the DS dimension of the class (`card_le_of_shatters`).

In the product, the colours of the two factors share their points. A pair of colourings is kept in
the pseudo-cube if a set `S` of indices certifies it (`Cert`): a set `K` with at least `h` indices
of its own colour must keep an index of another colour, inside `S` for the first colouring and
outside `S` for the second. When index `i` has to be recoloured, the colouring that does not use
`i` as a witness is recoloured, and `S` changes in at most one place (`Cert.closed`).
-/

namespace DirectSumDims

open Finset

section Certificate

variable {ι C : Type*} [DecidableEq ι] [DecidableEq C]

/-- The indices of `K` that have the private colour of `K`. -/
def agree (c : Finset ι → C) (t : ι → C) (K : Finset ι) : Finset ι :=
  K.filter fun i => t i = c K

/-- `S` certifies the pair `(t, t')`. -/
def Cert (c : Finset ι → C) (φ h : ℕ) (S : Finset ι) (t t' : ι → C) : Prop :=
  (∀ K, K.card = φ → h ≤ (agree c t K).card → ∃ i ∈ K, i ∈ S ∧ t i ≠ c K) ∧
    ∀ K, K.card = φ → h ≤ (agree c t' K).card → ∃ i ∈ K, i ∉ S ∧ t' i ≠ c K

variable {c : Finset ι → C} {φ h : ℕ} {S : Finset ι} {t t' : ι → C}

theorem Cert.swap [Fintype ι] (H : Cert c φ h S t t') : Cert c φ h Sᶜ t' t := by
  refine ⟨fun K hK hh => ?_, fun K hK hh => ?_⟩
  · obtain ⟨i, hi, hS, hne⟩ := H.2 K hK hh
    exact ⟨i, hi, mem_compl.2 hS, hne⟩
  · obtain ⟨i, hi, hS, hne⟩ := H.1 K hK hh
    exact ⟨i, hi, fun h' => mem_compl.1 h' hS, hne⟩

omit [DecidableEq ι] in
/-- A certified colouring completes no `K`. -/
theorem Cert.avoid (hφ : h < φ) (H : Cert c φ h S t t') {K : Finset ι} (hK : K.card = φ) :
    ∃ i ∈ K, t i ≠ c K := by
  by_cases hh : h ≤ (agree c t K).card
  · obtain ⟨i, hi, -, hne⟩ := H.1 K hK hh
    exact ⟨i, hi, hne⟩
  · by_contra hcon
    push Not at hcon
    have : agree c t K = K := filter_true_of_mem hcon
    rw [this] at hh
    omega

/-- If recolouring `i` gives `K` its `h`-th index of its own colour, the new colour is `c K`. -/
theorem eq_colour_of_new {i : ι} {y : C} {K : Finset ι} (hlow : (agree c t K).card < h)
    (hhigh : h ≤ (agree c (Function.update t i y) K).card) : y = c K := by
  by_contra hne
  refine absurd hhigh (not_le.2 (lt_of_le_of_lt (card_le_card fun j hj => ?_) hlow))
  obtain ⟨hjK, hj⟩ := mem_filter.1 hj
  have hji : j ≠ i := by
    rintro rfl
    exact hne (by simpa using hj)
  exact mem_filter.2 ⟨hjK, by simpa [Function.update_of_ne hji] using hj⟩

theorem card_agree_update (i : ι) (y : C) (K : Finset ι) :
    (agree c (Function.update t i y) K).card ≤ (agree c t K).card + 1 := by
  refine (card_le_card fun j hj => ?_).trans (card_insert_le i (agree c t K))
  by_cases hji : j = i
  · exact hji ▸ mem_insert_self _ _
  · obtain ⟨hjK, hj⟩ := mem_filter.1 hj
    exact mem_insert_of_mem (mem_filter.2 ⟨hjK, by simpa [Function.update_of_ne hji] using hj⟩)

/-- Different sets have different colours, so few sets have `h` indices of their own colour. -/
theorem card_high_mul_le [Fintype ι] (hc : Function.Injective c) (𝓗 : Finset (Finset ι))
    (h𝓗 : ∀ K ∈ 𝓗, h ≤ (agree c t K).card) : 𝓗.card * h ≤ Fintype.card ι := by
  have hdisj : ∀ K ∈ 𝓗, ∀ K' ∈ 𝓗, K ≠ K' → Disjoint (agree c t K) (agree c t K') := by
    intro K _ K' _ hne
    refine disjoint_left.2 fun j hj hj' => hne (hc ?_)
    rw [← (mem_filter.1 hj).2, ← (mem_filter.1 hj').2]
  calc 𝓗.card * h = ∑ _K ∈ 𝓗, h := by simp
    _ ≤ ∑ K ∈ 𝓗, (agree c t K).card := sum_le_sum h𝓗
    _ = (𝓗.biUnion (agree c t)).card := (card_biUnion hdisj).symm
    _ ≤ Fintype.card ι := card_le_univ _

/-- If `i ∈ S`, the second colouring may be recoloured at `i` in any way. -/
theorem Cert.step [Fintype ι] (hc : Function.Injective c) (hk : Fintype.card ι < h * (φ - h))
    (H : Cert c φ h S t t') {i : ι} (hi : i ∈ S) (y : C) :
    ∃ S', Cert c φ h S' t (Function.update t' i y) := by
  classical
  obtain ⟨Hl, Hr⟩ := H
  have old : ∀ K, K.card = φ → h ≤ (agree c t' K).card → ∀ S' ⊆ S,
      ∃ j ∈ K, j ∉ S' ∧ Function.update t' i y j ≠ c K := by
    intro K hK hhigh S' hS'
    obtain ⟨j, hj, hjS, hne⟩ := Hr K hK hhigh
    have hji : j ≠ i := fun e => hjS (e ▸ hi)
    exact ⟨j, hj, fun h' => hjS (hS' h'), by rwa [Function.update_of_ne hji]⟩
  by_cases hnew : ∃ K, K.card = φ ∧ h ≤ (agree c (Function.update t' i y) K).card ∧
      (agree c t' K).card < h
  · obtain ⟨K₀, hK₀, hhigh, hlow⟩ := hnew
    have hy := eq_colour_of_new hlow hhigh
    have hle := card_agree_update (c := c) (t := t') i y K₀
    let 𝓗 : Finset (Finset ι) := univ.filter fun K => K.card = φ ∧ h ≤ (agree c t K).card
    have hcount : 𝓗.card * h ≤ Fintype.card ι :=
      card_high_mul_le hc 𝓗 fun K hK => (mem_filter.1 hK).2.2
    have hlt : 𝓗.card < φ - h := by
      by_contra hge
      have h1 := Nat.mul_le_mul_right h (not_lt.1 hge)
      have h2 : (φ - h) * h = h * (φ - h) := Nat.mul_comm _ _
      omega
    have : Nonempty ι := ⟨i⟩
    choose! w hwK hwS hwne using Hl
    obtain ⟨i', hi'K, hi'W, hi'ne⟩ : ∃ i' ∈ K₀, i' ∉ 𝓗.image w ∧
        Function.update t' i y i' ≠ c K₀ := by
      by_contra hcon
      push Not at hcon
      have hsub : K₀ ⊆ 𝓗.image w ∪ agree c (Function.update t' i y) K₀ := by
        intro j hj
        by_cases hjw : j ∈ 𝓗.image w
        · exact mem_union_left _ hjw
        · exact mem_union_right _ (mem_filter.2 ⟨hj, hcon j hj hjw⟩)
      have h1 := card_le_card hsub
      have h2 := card_union_le (𝓗.image w) (agree c (Function.update t' i y) K₀)
      have h3 : (𝓗.image w).card ≤ 𝓗.card := card_image_le
      omega
    refine ⟨S.erase i', fun K hK hh => ?_, fun K hK hh => ?_⟩
    · refine ⟨w K, hwK K hK hh, mem_erase.2 ⟨fun e => hi'W ?_, hwS K hK hh⟩, hwne K hK hh⟩
      exact e ▸ mem_image_of_mem w (mem_filter.2 ⟨mem_univ _, hK, hh⟩)
    · by_cases hold : h ≤ (agree c t' K).card
      · exact old K hK hold _ (erase_subset _ _)
      · have hKK : K = K₀ := hc ((eq_colour_of_new (not_le.1 hold) hh).symm.trans hy)
        subst hKK
        exact ⟨i', hi'K, notMem_erase _ _, hi'ne⟩
  · push Not at hnew
    exact ⟨S, Hl, fun K hK hh => old K hK (hnew K hK hh) S subset_rfl⟩

/-- One of the two colourings can be recoloured at `i`, whatever the new colours are. -/
theorem Cert.closed [Fintype ι] (hc : Function.Injective c)
    (hk : Fintype.card ι < h * (φ - h)) (H : Cert c φ h S t t') (i : ι) (x y : C) :
    (∃ S', Cert c φ h S' (Function.update t i x) t') ∨
      ∃ S', Cert c φ h S' t (Function.update t' i y) := by
  by_cases hi : i ∈ S
  · exact Or.inr (H.step hc hk hi y)
  · obtain ⟨S', H'⟩ := H.swap.step hc hk (mem_compl.2 hi) x
    exact Or.inl ⟨S'ᶜ, H'.swap⟩

end Certificate

/-- The points of the domain: a base point, and for every index a colour and its follower. -/
inductive Pt (ι : Type) : Type
  | base : Pt ι
  | T : ι → Pt ι
  | X : ι → Pt ι
  deriving DecidableEq, Fintype

section Class

variable {ι : Type} [DecidableEq ι] {N : ℕ}

/-- The class: a colouring that completes no `K`, with followers. -/
def cls (c : Finset ι → ZMod N) (φ : ℕ) : Set (Pt ι → ZMod N) :=
  {f | f .base = 0 ∧ (∀ i, f (.X i) = f (.T i) ∨ f (.X i) = f (.T i) + 1) ∧
    ∀ K : Finset ι, K.card = φ → ∃ i ∈ K, f (.T i) ≠ c K}

variable {c : Finset ι → ZMod N} {φ : ℕ}

omit [DecidableEq ι] in
theorem move {S : Finset (Pt ι)} {P : Finset (Pt ι → ZMod N)} (hP : IsPseudoCube S P)
    (hreal : ∀ p ∈ P, ∃ f ∈ cls c φ, ∀ x ∈ S, f x = p x) {i : ι} (hT : Pt.T i ∈ S)
    (hX : Pt.X i ∈ S) {p : Pt ι → ZMod N} (hp : p ∈ P) :
    ∃ q ∈ P, q (.T i) = p (.T i) + 1 ∧ ∀ z ∈ S, z ≠ .T i → z ≠ .X i → q z = p z := by
  have pair : ∀ p ∈ P, p (.X i) = p (.T i) ∨ p (.X i) = p (.T i) + 1 := by
    intro p hp
    obtain ⟨f, hf, hfp⟩ := hreal p hp
    rw [← hfp _ hT, ← hfp _ hX]
    exact hf.2.1 i
  have moveT : ∀ p ∈ P, p (.X i) = p (.T i) + 1 →
      ∃ q ∈ P, q (.T i) = p (.T i) + 1 ∧ ∀ z ∈ S, z ≠ .T i → z ≠ .X i → q z = p z := by
    intro p hp hpX
    obtain ⟨q, hq, hne, hagree⟩ := hP.2 p hp (.T i) hT
    refine ⟨q, hq, ?_, fun z hz hzT _ => hagree z hz hzT⟩
    have hqX : q (.X i) = p (.X i) := hagree _ hX (by simp)
    rcases pair q hq with h | h
    · rw [← h, hqX, hpX]
    · exact absurd (add_right_cancel (h.symm.trans (hqX.trans hpX))) hne
  rcases pair p hp with h | h
  · obtain ⟨q, hq, hne, hagree⟩ := hP.2 p hp (.X i) hX
    have hqT : q (.T i) = p (.T i) := hagree _ hT (by simp)
    have hqX : q (.X i) = q (.T i) + 1 := by
      rcases pair q hq with h' | h'
      · exact absurd (h'.trans (hqT.trans h.symm)) hne
      · exact h'
    obtain ⟨r, hr, hrT, hragree⟩ := moveT q hq hqX
    refine ⟨r, hr, by rw [hrT, hqT], fun z hz hzT hzX => ?_⟩
    rw [hragree z hz hzT hzX, hagree z hz hzX]
  · exact moveT p hp h

omit [DecidableEq ι] in
/-- In a pseudo-cube the colour of an index with both points in `S` can be changed at will. -/
theorem recolour [NeZero N] {S : Finset (Pt ι)} {P : Finset (Pt ι → ZMod N)}
    (hP : IsPseudoCube S P) (hreal : ∀ p ∈ P, ∃ f ∈ cls c φ, ∀ x ∈ S, f x = p x) {i : ι}
    (hT : Pt.T i ∈ S) (hX : Pt.X i ∈ S) {p : Pt ι → ZMod N} (hp : p ∈ P) (a : ZMod N) :
    ∃ q ∈ P, q (.T i) = a ∧ ∀ z ∈ S, z ≠ .T i → z ≠ .X i → q z = p z := by
  have key : ∀ n : ℕ, ∃ q ∈ P, q (.T i) = p (.T i) + n ∧
      ∀ z ∈ S, z ≠ .T i → z ≠ .X i → q z = p z := by
    intro n
    induction n with
    | zero => exact ⟨p, hp, by simp, fun _ _ _ _ => rfl⟩
    | succ n ih =>
      obtain ⟨q, hq, hqT, hqz⟩ := ih
      obtain ⟨r, hr, hrT, hrz⟩ := move hP hreal hT hX hq
      refine ⟨r, hr, by rw [hrT, hqT]; push_cast; ring, fun z hz h1 h2 => ?_⟩
      rw [hrz z hz h1 h2, hqz z hz h1 h2]
  obtain ⟨q, hq, hqT, hqz⟩ := key (a - p (.T i)).val
  refine ⟨q, hq, ?_, hqz⟩
  rw [hqT, ZMod.natCast_zmod_val]
  ring

/-- The DS dimension of the class is at most `k + φ - 1`. -/
theorem card_le_of_shatters [Fintype ι] [NeZero N] (hφ : 0 < φ) {S : Finset (Pt ι)}
    (hS : DSShatters (cls c φ) S) : S.card ≤ Fintype.card ι + φ - 1 := by
  classical
  obtain ⟨P, hP, hreal⟩ := hS
  have hbase : Pt.base ∉ S := by
    intro hb
    obtain ⟨p, hp⟩ := hP.1
    obtain ⟨q, hq, hne, -⟩ := hP.2 p hp _ hb
    obtain ⟨f, hf, hfp⟩ := hreal p hp
    obtain ⟨g, hg, hgq⟩ := hreal q hq
    exact hne (by rw [← hfp _ hb, ← hgq _ hb, hf.1, hg.1])
  let A : Finset ι := univ.filter fun i => Pt.T i ∈ S
  let B : Finset ι := univ.filter fun i => Pt.X i ∈ S
  have hcover : S ⊆ A.image Pt.T ∪ B.image Pt.X := by
    intro z hz
    cases z with
    | base => exact absurd hz hbase
    | T i => exact mem_union_left _ (mem_image_of_mem _ (mem_filter.2 ⟨mem_univ _, hz⟩))
    | X i => exact mem_union_right _ (mem_image_of_mem _ (mem_filter.2 ⟨mem_univ _, hz⟩))
  have h1 := card_le_card hcover
  have h2 := card_union_le (A.image Pt.T) (B.image Pt.X)
  have h3 : (A.image Pt.T).card ≤ A.card := card_image_le
  have h4 : (B.image Pt.X).card ≤ B.card := card_image_le
  have h5 := card_union_add_card_inter A B
  have h6 : (A ∪ B).card ≤ Fintype.card ι := card_le_univ _
  suffices hsmall : (A ∩ B).card < φ by omega
  by_contra hge
  obtain ⟨K, hKsub, hK⟩ := exists_subset_card_eq (not_lt.1 hge)
  have fill : ∀ L : Finset ι, L ⊆ A ∩ B → ∃ p ∈ P, ∀ i ∈ L, p (.T i) = c K := by
    intro L
    induction L using Finset.induction_on with
    | empty =>
      intro _
      obtain ⟨p, hp⟩ := hP.1
      exact ⟨p, hp, by simp⟩
    | @insert i L hiL ih =>
      intro hsub
      obtain ⟨p, hp, hpL⟩ := ih ((subset_insert i L).trans hsub)
      have hiAB := mem_inter.1 (hsub (mem_insert_self i L))
      obtain ⟨q, hq, hqi, hqz⟩ := recolour hP hreal (mem_filter.1 hiAB.1).2
        (mem_filter.1 hiAB.2).2 hp (c K)
      refine ⟨q, hq, fun j hj => ?_⟩
      rcases mem_insert.1 hj with rfl | hj
      · exact hqi
      · have hjA := (mem_inter.1 (hsub (mem_insert_of_mem hj))).1
        rw [hqz _ (mem_filter.1 hjA).2 (fun e => hiL (Pt.T.inj e ▸ hj)) (by simp)]
        exact hpL j hj
  obtain ⟨p, hp, hpK⟩ := fill K hKsub
  obtain ⟨f, hf, hfp⟩ := hreal p hp
  obtain ⟨i, hi, hne⟩ := hf.2.2 K hK
  have hiS := (mem_filter.1 (mem_inter.1 (hKsub hi)).1).2
  exact hne ((hfp _ hiS).trans (hpK i hi))

/-- A follower can always be moved, without touching the colours. -/
theorem change_follower [Fact (1 < N)] {f : Pt ι → ZMod N} (hf : f ∈ cls c φ) (i : ι) :
    ∃ v, v ≠ f (.X i) ∧ Function.update f (.X i) v ∈ cls c φ := by
  have hupd : ∀ v, v = f (.T i) ∨ v = f (.T i) + 1 →
      Function.update f (.X i) v ∈ cls c φ := by
    intro v hv
    refine ⟨by simpa using hf.1, fun j => ?_, fun K hK => by simpa using hf.2.2 K hK⟩
    by_cases hj : j = i
    · subst hj
      simpa using hv
    · have : Pt.X j ≠ Pt.X i := fun e => hj (Pt.X.inj e)
      simpa [Function.update_of_ne this] using hf.2.1 j
  rcases hf.2.1 i with h | h
  · exact ⟨f (.T i) + 1, by rw [h]; simp, hupd _ (Or.inr rfl)⟩
  · exact ⟨f (.T i), by rw [h]; simp, hupd _ (Or.inl rfl)⟩

theorem update_colour_comp (f : Pt ι → ZMod N) (i : ι) (v : ZMod N) :
    (fun j => Function.update f (.T i) v (.T j)) =
      Function.update (fun j => f (.T j)) i v := by
  funext j
  by_cases hj : j = i
  · subst hj
    simp
  · have : Pt.T j ≠ Pt.T i := fun e => hj (Pt.T.inj e)
    simp [Function.update_of_ne this, Function.update_of_ne hj]

/-- A colour can be moved so that its follower stays legal. -/
theorem change_colour [Fact (1 < N)] {f : Pt ι → ZMod N} (hf : f ∈ cls c φ) (i : ι) :
    ∃ v, v ≠ f (.T i) ∧
      ((∀ K : Finset ι, K.card = φ →
          ∃ j ∈ K, Function.update (fun j => f (.T j)) i v j ≠ c K) →
        Function.update f (.T i) v ∈ cls c φ) := by
  have hupd : ∀ v, f (.X i) = v ∨ f (.X i) = v + 1 →
      ((∀ K : Finset ι, K.card = φ →
          ∃ j ∈ K, Function.update (fun j => f (.T j)) i v j ≠ c K) →
        Function.update f (.T i) v ∈ cls c φ) := by
    intro v hv havoid
    refine ⟨by simpa using hf.1, fun j => ?_, fun K hK => ?_⟩
    · by_cases hj : j = i
      · subst hj
        simpa using hv
      · have : Pt.T j ≠ Pt.T i := fun e => hj (Pt.T.inj e)
        simpa [Function.update_of_ne this] using hf.2.1 j
    · obtain ⟨j, hj, hne⟩ := havoid K hK
      rw [← update_colour_comp] at hne
      exact ⟨j, hj, hne⟩
  rcases hf.2.1 i with h | h
  · exact ⟨f (.T i) - 1, by simp, hupd _ (Or.inr (by rw [h]; ring))⟩
  · exact ⟨f (.T i) + 1, by simp, hupd _ (Or.inl h)⟩

end Class

section Product

variable {ι κ : Type} [DecidableEq ι] [DecidableEq κ] {N : ℕ}

/-- `cls c φ` with a free binary label at every point of `κ`. -/
def clsPlus (κ : Type) (c : Finset ι → ZMod N) (φ : ℕ) : Set (Pt ι ⊕ κ → ZMod N) :=
  {g | (fun x => g (.inl x)) ∈ cls c φ ∧ ∀ j, g (.inr j) = 0 ∨ g (.inr j) = 1}

variable {c : Finset ι → ZMod N} {φ h : ℕ}

omit [DecidableEq κ] in
/-- The free labels add at most one each to the DS dimension. -/
theorem card_le_of_shatters_plus [Fintype ι] [Fintype κ] [NeZero N] (hφ : 0 < φ)
    {S : Finset (Pt ι ⊕ κ)} (hS : DSShatters (clsPlus κ c φ) S) :
    S.card ≤ Fintype.card ι + φ - 1 + Fintype.card κ := by
  classical
  obtain ⟨P, hP, hreal⟩ := hS
  have hleft : DSShatters (cls c φ) S.toLeft := by
    refine ⟨P.image fun p x => p (.inl x), ⟨hP.1.image _, ?_⟩, ?_⟩
    · intro p' hp' x hx
      obtain ⟨p, hp, rfl⟩ := mem_image.1 hp'
      obtain ⟨q, hq, hne, hagree⟩ := hP.2 p hp (.inl x) (mem_toLeft.1 hx)
      exact ⟨_, mem_image_of_mem _ hq, hne, fun z hz hzx =>
        hagree _ (mem_toLeft.1 hz) fun e => hzx (Sum.inl.inj e)⟩
    · intro p' hp'
      obtain ⟨p, hp, rfl⟩ := mem_image.1 hp'
      obtain ⟨g, hg, hgp⟩ := hreal p hp
      exact ⟨_, hg.1, fun x hx => hgp _ (mem_toLeft.1 hx)⟩
  have h1 := card_le_of_shatters hφ hleft
  have h2 : S.toRight.card ≤ Fintype.card κ := card_le_univ _
  have h3 := card_toLeft_add_card_toRight (u := S)
  omega

/-- The points of the product: the colours are shared, the followers and free labels are not. -/
def pt : ι ⊕ ι ⊕ ι ⊕ κ → Pt ι × (Pt ι ⊕ κ)
  | .inl i => (.T i, .inl (.T i))
  | .inr (.inl i) => (.X i, .inl .base)
  | .inr (.inr (.inl i)) => (.base, .inl (.X i))
  | .inr (.inr (.inr j)) => (.base, .inr j)

omit [DecidableEq ι] [DecidableEq κ] in
theorem pt_injective : Function.Injective (pt : ι ⊕ ι ⊕ ι ⊕ κ → Pt ι × (Pt ι ⊕ κ)) := by
  rintro (i | i | i | i) (j | j | j | j) hij <;> simp_all [pt]

/-- The pairs `(f, g)` whose colourings are certified. -/
def Good (c : Finset ι → ZMod N) (φ h : ℕ) (f : Pt ι → ZMod N) (g : Pt ι ⊕ κ → ZMod N) : Prop :=
  f ∈ cls c φ ∧ g ∈ clsPlus κ c φ ∧
    ∃ S, Cert c φ h S (fun i => f (.T i)) fun i => g (.inl (.T i))

theorem update_inl (g : Pt ι ⊕ κ → ZMod N) (a : Pt ι) (v : ZMod N) :
    (fun x => Function.update g (.inl a) v (.inl x)) = Function.update (fun x => g (.inl x)) a v := by
  funext x
  by_cases hx : x = a
  · subst hx
    simp
  · have : (Sum.inl x : Pt ι ⊕ κ) ≠ .inl a := fun e => hx (Sum.inl.inj e)
    simp [Function.update_of_ne this, Function.update_of_ne hx]

/-- At every point a certified pair has a certified partner that differs exactly there. -/
theorem Good.partner [Fintype ι] [Fact (1 < N)] (hc : Function.Injective c)
    (hk : Fintype.card ι < h * (φ - h)) {f : Pt ι → ZMod N} {g : Pt ι ⊕ κ → ZMod N}
    (H : Good c φ h f g) (z : ι ⊕ ι ⊕ ι ⊕ κ) :
    ∃ f' g', Good c φ h f' g' ∧
      (f' (pt z).1, g' (pt z).2) ≠ (f (pt z).1, g (pt z).2) ∧
      ∀ y, y ≠ z → (f' (pt y).1, g' (pt y).2) = (f (pt y).1, g (pt y).2) := by
  obtain ⟨hf, hg, S, hS⟩ := H
  have hφ : h < φ := by
    by_contra hle
    have : φ - h = 0 := by omega
    rw [this] at hk
    omega
  rcases z with i | i | i | j
  · obtain ⟨v, hv, hfv⟩ := change_colour hf i
    obtain ⟨w, hw, hgw⟩ := change_colour hg.1 i
    rcases hS.closed hc hk i v w with ⟨S', hS'⟩ | ⟨S', hS'⟩
    · refine ⟨Function.update f (.T i) v, g, ⟨hfv fun K hK => hS'.avoid hφ hK, hg, S', ?_⟩, ?_, ?_⟩
      · rwa [update_colour_comp]
      · simpa [pt] using hv
      · rintro (y | y | y | y) hy
        · have : Pt.T y ≠ Pt.T i := fun e => hy (by rw [Pt.T.inj e])
          simp [pt, Function.update_of_ne this]
        all_goals simp [pt]
    · have hcomp := update_colour_comp (fun x => g (.inl x)) i w
      refine ⟨f, Function.update g (.inl (.T i)) w, ⟨hf, ⟨?_, ?_⟩, S', ?_⟩, ?_, ?_⟩
      · rw [update_inl]
        exact hgw fun K hK => hS'.swap.avoid hφ hK
      · intro j
        simpa using hg.2 j
      · have e : (fun j => Function.update g (.inl (.T i)) w (.inl (.T j))) =
            Function.update (fun j => g (.inl (.T j))) i w := by
          rw [← hcomp]
          funext j
          exact congrFun (update_inl g (.T i) w) (.T j)
        rwa [e]
      · simpa [pt] using hw
      · rintro (y | y | y | y) hy
        · have : (Sum.inl (Pt.T y) : Pt ι ⊕ κ) ≠ .inl (.T i) :=
            fun e => hy (by rw [Pt.T.inj (Sum.inl.inj e)])
          simp [pt, Function.update_of_ne this]
        all_goals simp [pt]
  · obtain ⟨v, hv, hfv⟩ := change_follower hf i
    refine ⟨Function.update f (.X i) v, g, ⟨hfv, hg, S, by simpa using hS⟩, ?_, ?_⟩
    · simpa [pt] using hv
    · rintro (y | y | y | y) hy
      · simp [pt]
      · have : Pt.X y ≠ Pt.X i := fun e => hy (by rw [Pt.X.inj e])
        simp [pt, Function.update_of_ne this]
      all_goals simp [pt]
  · obtain ⟨w, hw, hgw⟩ := change_follower hg.1 i
    refine ⟨f, Function.update g (.inl (.X i)) w, ⟨hf, ⟨?_, ?_⟩, S, by simpa using hS⟩, ?_, ?_⟩
    · rwa [update_inl]
    · intro j
      simpa using hg.2 j
    · simpa [pt] using hw
    · rintro (y | y | y | y) hy
      · simp [pt]
      · simp [pt]
      · have : (Sum.inl (Pt.X y) : Pt ι ⊕ κ) ≠ .inl (.X i) :=
          fun e => hy (by rw [Pt.X.inj (Sum.inl.inj e)])
        simp [pt, Function.update_of_ne this]
      · simp [pt]
  · obtain ⟨w, hw, hw01⟩ : ∃ w : ZMod N, w ≠ g (.inr j) ∧ (w = 0 ∨ w = 1) := by
      rcases hg.2 j with e | e
      · exact ⟨1, by rw [e]; exact one_ne_zero, Or.inr rfl⟩
      · exact ⟨0, by rw [e]; exact zero_ne_one, Or.inl rfl⟩
    refine ⟨f, Function.update g (.inr j) w, ⟨hf, ⟨by simpa using hg.1, ?_⟩, S, by simpa using hS⟩,
      ?_, ?_⟩
    · intro l
      by_cases hl : l = j
      · subst hl
        simpa using hw01
      · have : (Sum.inr l : Pt ι ⊕ κ) ≠ .inr j := fun e => hl (Sum.inr.inj e)
        simpa [Function.update_of_ne this] using hg.2 l
    · simpa [pt] using hw
    · rintro (y | y | y | y) hy
      · simp [pt]
      · simp [pt]
      · simp [pt]
      · have : (Sum.inr y : Pt ι ⊕ κ) ≠ .inr j := fun e => hy (by rw [Sum.inr.inj e])
        simp [pt, Function.update_of_ne this]

/-- The product DS-shatters `3 k + e` points. -/
theorem shatters_product [Fintype ι] [Fintype κ] [Fact (1 < N)] (hc : Function.Injective c)
    (hh : 0 < h) (hk : Fintype.card ι < h * (φ - h)) {ν : ZMod N} (hν : ∀ K, c K ≠ ν) :
    DSShatters (prod (cls c φ) (clsPlus κ c φ)) (univ.map ⟨pt, pt_injective⟩) := by
  classical
  have : NeZero N := ⟨by have := Fact.out (p := 1 < N); omega⟩
  let Q : Set (Pt ι × (Pt ι ⊕ κ) → ZMod N × ZMod N) :=
    {q | ∃ f g, Good c φ h f g ∧ q = fun s => (f s.1, g s.2)}
  have hQ : Q.Finite := Set.toFinite Q
  refine ⟨hQ.toFinset, ⟨?_, ?_⟩, ?_⟩
  · let f₀ : Pt ι → ZMod N := fun x => match x with
      | .base => 0
      | _ => ν
    have hφ : 0 < φ := by
      rcases Nat.eq_zero_or_pos φ with e | e
      · subst e
        simp at hk
      · exact e
    have hf₀ : f₀ ∈ cls c φ := by
      refine ⟨rfl, fun _ => Or.inl rfl, fun K hK => ?_⟩
      obtain ⟨i, hi⟩ := card_pos.1 (hK ▸ hφ)
      exact ⟨i, hi, (hν K).symm⟩
    let g₀ : Pt ι ⊕ κ → ZMod N := Sum.elim f₀ fun _ => 0
    have hno : ∀ K : Finset ι, ¬ h ≤ (agree c (fun _ => ν) K).card := by
      intro K hle
      have : agree c (fun _ => ν) K = ∅ := filter_false_of_mem fun _ _ => (hν K).symm
      rw [this, card_empty] at hle
      omega
    exact ⟨_, hQ.mem_toFinset.2 ⟨f₀, g₀, ⟨hf₀, ⟨hf₀, fun _ => Or.inl rfl⟩, ∅,
      fun K _ hle => absurd hle (hno K), fun K _ hle => absurd hle (hno K)⟩, rfl⟩⟩
  · intro p hp x hx
    obtain ⟨f, g, hfg, rfl⟩ := hQ.mem_toFinset.1 hp
    obtain ⟨z, -, rfl⟩ := mem_map.1 hx
    obtain ⟨f', g', hfg', hne, hagree⟩ := hfg.partner hc hk z
    refine ⟨_, hQ.mem_toFinset.2 ⟨f', g', hfg', rfl⟩, hne, fun y hy hyz => ?_⟩
    obtain ⟨y, -, rfl⟩ := mem_map.1 hy
    exact hagree y fun e => hyz (by rw [e])
  · intro p hp
    obtain ⟨f, g, hfg, rfl⟩ := hQ.mem_toFinset.1 hp
    exact ⟨_, ⟨f, hfg.1, g, hfg.2.1, fun _ => rfl⟩, fun _ _ => rfl⟩

end Product

/-- For `0 < h` and `k < h (φ - h)` there are finite classes `F` and `G` that DS-shatter no set of
more than `k + φ - 1` and `k + φ - 1 + e` points, whose product DS-shatters `3 k + e` points. -/
theorem ds_lower (h k φ e : ℕ) (hh : 0 < h) (hk : k < h * (φ - h)) :
    ∃ (X₁ X₂ Y : Type) (_ : Fintype X₁) (_ : Fintype X₂) (_ : Fintype Y) (F : Set (X₁ → Y))
      (G : Set (X₂ → Y)), (∀ S, DSShatters F S → S.card ≤ k + φ - 1) ∧
        (∀ S, DSShatters G S → S.card ≤ k + φ - 1 + e) ∧
        ∃ S : Finset (X₁ × X₂), S.card = 3 * k + e ∧ DSShatters (prod F G) S := by
  classical
  let N := 2 ^ k + 1
  have hN : 1 < N := by
    have : 0 < 2 ^ k := by positivity
    omega
  have : Fact (1 < N) := ⟨hN⟩
  have : NeZero N := ⟨by omega⟩
  have hφ : 0 < φ := by
    rcases Nat.eq_zero_or_pos φ with e | e
    · subst e
      simp at hk
    · exact e
  have hcard : Fintype.card (Option (Finset (Fin k))) = Fintype.card (ZMod N) := by
    simp [N, ZMod.card]
  let E := Fintype.equivOfCardEq hcard
  let c : Finset (Fin k) → ZMod N := fun K => E (some K)
  have hc : Function.Injective c := fun K K' hKK => Option.some.inj (E.injective hKK)
  have hν : ∀ K, c K ≠ E none := fun K hK => by simpa using E.injective hK
  have hk' : Fintype.card (Fin k) < h * (φ - h) := by simpa using hk
  refine ⟨Pt (Fin k), Pt (Fin k) ⊕ Fin e, ZMod N, inferInstance, inferInstance, inferInstance,
    cls c φ, clsPlus (Fin e) c φ, fun S hS => ?_, fun S hS => ?_,
    univ.map ⟨pt, pt_injective⟩, ?_, shatters_product hc hh hk' hν⟩
  · simpa using card_le_of_shatters hφ hS
  · simpa using card_le_of_shatters_plus hφ hS
  · simp
    ring

theorem dsLowerTheorem : DSLowerStatement := ds_lower

/-- The choice `k = n²`, `φ = 2 n + 1`, `h = n`: `d = (n + 1)² - 1` and `3 n² = 3 d - O(√d)`. -/
theorem ds_lower_square (n e : ℕ) (hn : 0 < n) :
    ∃ (X₁ X₂ Y : Type) (_ : Fintype X₁) (_ : Fintype X₂) (_ : Fintype Y) (F : Set (X₁ → Y))
      (G : Set (X₂ → Y)), (∀ S, DSShatters F S → S.card ≤ (n + 1) ^ 2 - 1) ∧
        (∀ S, DSShatters G S → S.card ≤ (n + 1) ^ 2 - 1 + e) ∧
        ∃ S : Finset (X₁ × X₂), S.card = 3 * n ^ 2 + e ∧ DSShatters (prod F G) S := by
  have hk : n ^ 2 < n * (2 * n + 1 - n) := by
    have : 2 * n + 1 - n = n + 1 := by omega
    rw [this]
    nlinarith
  have hd : n ^ 2 + (2 * n + 1) - 1 = (n + 1) ^ 2 - 1 := by
    have : (n + 1) ^ 2 = n ^ 2 + (2 * n + 1) := by ring
    omega
  simpa only [hd] using ds_lower n (n ^ 2) (2 * n + 1) e hn hk

end DirectSumDims
