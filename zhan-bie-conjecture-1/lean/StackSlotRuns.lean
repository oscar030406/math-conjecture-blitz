import StackLayouts

/-! Split a nonempty slot at one of its labels. The label is a boundary for all
later slots, so each later slot lies on one side and the lower slots come first. -/
namespace StackSingleGroupEquiv

open CyclicStack.StackMachine
open StackGroups (lowWord)
open StackAvoidance (Avoids231)

def Proper (ss : List Tree) : Prop := ∀ t ∈ ss, t ≠ .empty ∧ t.post.Pairwise (· > ·)

def Run (c n : ℕ) := {ss : List Tree //
  (lowWord ss).Perm (List.range' c n) ∧ Avoids231 (lowWord ss) ∧ Proper ss}

def OrderedAt (k x y : ℕ) : Prop := x < k ∨ k < y

private lemma avoid_prefix (as w : List ℕ) (asc : as.Pairwise (· < ·))
    (distinct : (as ++ w).Nodup) :
    Avoids231 (as.reverse ++ w) ↔
      Avoids231 w ∧ ∀ a ∈ as, w.Pairwise (OrderedAt a) := by
  have desc : as.reverse.Pairwise (· > ·) := List.pairwise_reverse.mpr asc
  have sep := (List.nodup_append.mp distinct).2.2
  unfold Avoids231
  rw [List.triplewise_append]
  constructor
  · rintro ⟨_, hw, cross, _⟩
    refine ⟨hw, fun a ha => (cross a (by simpa using ha)).imp_of_mem ?_⟩
    intro x y hx hy h
    have := sep a ha x hx
    have := sep a ha y hy
    unfold OrderedAt
    omega
  · rintro ⟨hw, cross⟩
    refine ⟨StackAvoidance.avoids_of_decreasing _ desc, hw, ?_, ?_⟩
    · intro a ha
      apply (cross a (by simpa using ha)).imp
      intro x y h bad
      unfold OrderedAt at h
      omega
    · intro z _
      apply desc.imp
      intro x y h bad
      exact Nat.lt_asymm h bad.2

abbrev Cross (t : Tree) (ss : List Tree) :=
  ∀ a ∈ t.inorder, (lowWord ss).Pairwise (OrderedAt a)

/-- The distinguished component stores its labels in increasing inorder.
The finished slots still store their original decreasing postorders. -/
abbrev Head (c n : ℕ) := {p : Tree × List Tree //
  (p.1.inorder ++ lowWord p.2).Perm (List.range' c n) ∧
  p.1.inorder.Pairwise (· < ·) ∧ Avoids231 (lowWord p.2) ∧ Proper p.2 ∧ Cross p.1 p.2}

def finish (p : Head c n) (t : Tree) (hp : t.post = p.val.1.inorder.reverse)
    (ne : t ≠ .empty) : Run c n := by
  refine ⟨t :: p.val.2, ?_, ?_, ?_⟩
  · change (t.post ++ lowWord p.val.2).Perm _
    rw [hp]
    exact ((List.reverse_perm _).append_right _).trans p.property.1
  · change Avoids231 (t.post ++ lowWord p.val.2)
    rw [hp, avoid_prefix _ _ p.property.2.1 (p.property.1.nodup_iff.mpr (List.nodup_range' _))]
    exact ⟨p.property.2.2.1, p.property.2.2.2.2⟩
  · intro u hu
    rcases List.mem_cons.mp hu with rfl | hu
    · exact ⟨ne, hp ▸ List.pairwise_reverse.mpr p.property.2.1⟩
    · exact p.property.2.2.2.1 u hu

def start (p : Run c n) (t u : Tree) (ss : List Tree) (he : p.val = t :: ss)
    (hp : u.inorder = t.post.reverse) : Head c n := by
  have ht := p.property.2.2 t (he ▸ List.mem_cons_self)
  have asc : u.inorder.Pairwise (· < ·) := hp ▸ List.pairwise_reverse.mpr ht.2
  have pperm := p.property.1
  have pav := p.property.2.1
  rw [he] at pperm pav
  have perm : (u.inorder ++ lowWord ss).Perm (List.range' c n) := by
    rw [hp]
    exact ((List.reverse_perm _).append_right _).trans pperm
  have av : Avoids231 (u.inorder.reverse ++ lowWord ss) := by
    change Avoids231 (t.post ++ lowWord ss) at pav
    simpa [hp] using pav
  have cross := (avoid_prefix _ _ asc (perm.nodup_iff.mpr (List.nodup_range' _))).mp av
  exact ⟨(u, ss), perm, asc, cross.1, fun v hv => p.property.2.2 v (he ▸ .tail _ hv), cross.2⟩

abbrev Below (k : ℕ) (ss : List Tree) := ∀ x ∈ lowWord ss, x < k
abbrev Above (k : ℕ) (ss : List Tree) := ∀ x ∈ lowWord ss, k < x

private lemma mono_slot (k : ℕ) (t : Tree) (desc : t.post.Pairwise (· > ·))
    (ord : t.post.Pairwise (OrderedAt k)) (ne : k ∉ t.post) :
    (∀ x ∈ t.post, x < k) ∨ (∀ x ∈ t.post, k < x) := by
  cases t with
  | empty => simp [Tree.post]
  | node l a r =>
    have na : k ≠ a := fun e => ne (by simp [Tree.post, e])
    simp only [Tree.post, List.pairwise_append, List.mem_singleton] at desc ord
    by_cases ha : a < k
    · left
      intro x hx
      rcases List.mem_append.mp hx with h | h
      · exact (ord.2.2 x h a rfl).resolve_right (by omega)
      · simpa only [List.mem_singleton.mp h] using ha
    · right
      intro x hx
      rcases List.mem_append.mp hx with h | h
      · have := desc.2.2 x h a rfl
        omega
      · have := List.mem_singleton.mp h
        omega

lemma split_forest (k : ℕ) (ss : List Tree) (good : Proper ss)
    (order : (lowWord ss).Pairwise (OrderedAt k)) (ne : k ∉ lowWord ss) :
    ∃ lo hi, ss = lo ++ hi ∧ Below k lo ∧ Above k hi := by
  induction ss with
  | nil => exact ⟨[], [], rfl, by simp [Below, lowWord], by simp [Above, lowWord]⟩
  | cons t ss ih =>
    have ht := good t (.head _)
    obtain ⟨oh, ot, cross⟩ := List.pairwise_append.mp order
    have hne : k ∉ t.post ∧ k ∉ lowWord ss := by
      simpa [lowWord] using ne
    rcases mono_slot k t ht.2 oh hne.1 with below | above
    · obtain ⟨lo, hi, rfl, bl, bu⟩ := ih (fun u hu => good u (.tail _ hu)) ot hne.2
      exact ⟨t :: lo, hi, rfl, fun x hx => (List.mem_append.mp hx).elim (below x) (bl x), bu⟩
    · refine ⟨[], t :: ss, rfl, by simp [Below, lowWord], ?_⟩
      intro x hx
      rcases List.mem_append.mp hx with h | h
      · exact above x h
      · obtain ⟨a, ha⟩ : ∃ a, a ∈ t.post := by
          cases t with
          | empty => exact (ht.1 rfl).elim
          | node l a r => exact ⟨a, by simp [Tree.post]⟩
        exact (cross a ha x h).resolve_left (by have := above a ha; omega)

private def rootKey : Tree → ℕ
  | .empty => 0
  | .node _ k _ => k

lemma filter_forest (k : ℕ) (lo hi : List Tree) (lp : Proper lo) (rp : Proper hi)
    (ll : Below k lo) (rr : Above k hi) :
    (lo ++ hi).filter (fun t => rootKey t < k) = lo := by
  have key (t : Tree) (ne : t ≠ .empty) : rootKey t ∈ t.post := by
    cases t <;> simp_all [rootKey, Tree.post]
  have member {t : Tree} {ss : List Tree} (h : t ∈ ss) (ne : t ≠ .empty) :
      rootKey t ∈ lowWord ss := List.mem_flatMap.mpr ⟨t, h, key t ne⟩
  rw [List.filter_append,
    List.filter_eq_self.mpr (fun t ht => decide_eq_true (ll _ (member ht (lp t ht).1))),
    List.filter_eq_nil_iff.mpr (fun t ht => by
      simpa using Nat.not_lt.mpr (rr _ (member ht (rp t ht).1)).le)]
  simp

lemma lowWord_append (ss ts : List Tree) : lowWord (ss ++ ts) = lowWord ss ++ lowWord ts := by
  simp [lowWord]

lemma proper_append (ss ts : List Tree) : Proper (ss ++ ts) ↔ Proper ss ∧ Proper ts := by
  simp [Proper, List.mem_append, or_imp, forall_and]
  tauto

private lemma perm_pivot (c i j : ℕ) (l r : List ℕ)
    (lo : ∀ x ∈ l, x < c+i) (hi : ∀ x ∈ r, c+i < x) :
    (l ++ (c+i) :: r).Perm (List.range' c (i+j+1)) ↔
      l.Perm (List.range' c i) ∧ r.Perm (List.range' (c+i+1) j) := by
  have e : List.range' c (i+j+1) =
      List.range' c i ++ (c+i) :: List.range' (c+i+1) j := by
    rw [show i+j+1 = i+(j+1) by omega, ← List.range'_append_1, List.range'_succ]
  rw [e]
  have filt (xs ys : List ℕ) (hx : ∀ x ∈ xs, x < c+i) (hy : ∀ y ∈ ys, c+i < y) :
      ((xs ++ (c+i) :: ys).filter (fun x => x < c+i) = xs) ∧
      ((xs ++ (c+i) :: ys).filter (fun x => c+i < x) = ys) := by
    have xl := (List.filter_eq_self (p := fun x => decide (x < c+i))).mpr
      (fun x h => decide_eq_true (hx x h))
    have yr := (List.filter_eq_self (p := fun x => decide (c+i < x))).mpr
      (fun x h => decide_eq_true (hy x h))
    have xr := (List.filter_eq_nil_iff (p := fun x => decide (c+i < x))).mpr
      (fun x h => by simpa using Nat.not_lt.mpr (hx x h).le)
    have yl := (List.filter_eq_nil_iff (p := fun x => decide (x < c+i))).mpr
      (fun x h => by simpa using Nat.not_lt.mpr (hy x h).le)
    simp [List.filter_append, xl, yl, xr, yr]
  obtain ⟨el, er⟩ := filt l r lo hi
  obtain ⟨fl, fr⟩ := filt (List.range' c i) (List.range' (c+i+1) j)
    (fun x h => (List.mem_range'_1.mp h).2) (fun x h => (List.mem_range'_1.mp h).1)
  constructor
  · intro h
    exact ⟨el ▸ fl ▸ h.filter _, er ▸ fr ▸ h.filter _⟩
  · rintro ⟨hl, hr⟩
    exact hl.append (hr.cons _)

private lemma rearrange (l r u v : List ℕ) (k : ℕ) :
    ((l ++ k :: r) ++ (u ++ v)).Perm ((l ++ u) ++ k :: (r ++ v)) := by
  simp only [List.append_assoc, List.cons_append]
  exact (List.perm_append_comm_assoc (k :: r) u v).append_left l

private lemma join_cross (k : ℕ) (l r : Tree) (u v : List Tree)
    (la : ∀ x ∈ l.inorder, x < k) (ra : ∀ x ∈ r.inorder, k < x)
    (lo : Below k u) (hi : Above k v) (cl : Cross l u) (cr : Cross r v) :
    Cross (.node l k r) (u ++ v) := by
  intro a ha
  rw [Tree.inorder] at ha
  rw [lowWord_append, List.pairwise_append]
  rcases List.mem_append.mp ha with left | right
  · have ak := la a left
    have upper : ∀ x ∈ lowWord v, a < x := fun x hx => ak.trans (hi x hx)
    exact ⟨cl a left, List.pairwise_of_forall_mem_list (fun _ _ x hx => Or.inr (upper x hx)),
      fun _ _ x hx => Or.inr (upper x hx)⟩
  · rcases List.mem_cons.mp right with rfl | right
    · exact ⟨List.pairwise_of_forall_mem_list (fun x hx _ _ => Or.inl (lo x hx)),
        List.pairwise_of_forall_mem_list (fun _ _ x hx => Or.inr (hi x hx)),
        fun x hx _ _ => Or.inl (lo x hx)⟩
    · have ka := ra a right
      have lower : ∀ x ∈ lowWord u, x < a := fun x hx => (lo x hx).trans ka
      exact ⟨List.pairwise_of_forall_mem_list (fun x hx _ _ => Or.inl (lower x hx)),
        cr a right, fun x hx _ _ => Or.inl (lower x hx)⟩

abbrev Fork (c n : ℕ) := Σ i : Fin (n+1), Head c i × Head (c+i+1) (n-i)
abbrev OpenNode (c n : ℕ) := {p : Head c n // p.val.1 ≠ .empty}

/-- Glue two ranges around their common pivot in inorder. -/
def forkHead (p : Fork c n) : OpenNode c (n+1) := by
  obtain ⟨i, l, r⟩ := p
  let k := c+i.val
  have lo : ∀ x ∈ l.val.1.inorder ++ lowWord l.val.2, x < k := fun _ h =>
    (List.mem_range'_1.mp (l.property.1.mem_iff.mp h)).2
  have hi : ∀ x ∈ r.val.1.inorder ++ lowWord r.val.2, k < x := fun _ h =>
    (List.mem_range'_1.mp (r.property.1.mem_iff.mp h)).1
  have ln (x) (h : x ∈ l.val.1.inorder) := lo x (List.mem_append_left _ h)
  have rn (x) (h : x ∈ r.val.1.inorder) := hi x (List.mem_append_left _ h)
  have ls : Below k l.val.2 := fun x h => lo x (List.mem_append_right _ h)
  have rs : Above k r.val.2 := fun x h => hi x (List.mem_append_right _ h)
  obtain ⟨lp, la, lv, lg, lc⟩ := l.property
  obtain ⟨rp, ra, rv, rg, rc⟩ := r.property
  refine ⟨⟨(.node l.val.1 k r.val.1, l.val.2 ++ r.val.2), ?_, ?_, ?_,
    (proper_append _ _).mpr ⟨lg, rg⟩, join_cross k _ _ _ _ ln rn ls rs lc rc⟩, by simp⟩
  · simp only [Tree.inorder, lowWord_append]
    apply (rearrange _ _ _ _ k).trans
    have e : i.val+(n-i.val)+1 = n+1 := by omega
    simpa only [e] using (perm_pivot c i.val (n-i.val) _ _ lo hi).mpr ⟨lp, rp⟩
  · exact List.pairwise_append.mpr ⟨la, List.pairwise_cons.mpr ⟨rn, ra⟩, fun x hx y hy =>
      (List.mem_cons.mp hy).elim (fun e => e ▸ ln x hx) (fun h => (ln x hx).trans (rn y h))⟩
  · rw [lowWord_append]
    exact StackAvoidance.append_separated _ _ lv rv
      (fun x hx y hy => ((ls x hx).trans (rs y hy)).le)

private lemma fork_surjective (c n : ℕ) : Function.Surjective (@forkHead c n) := by
  rintro ⟨⟨⟨t, ss⟩, perm, asc, av, proper, cross⟩, ne⟩
  cases t with
  | empty => exact (ne rfl).elim
  | node l k r =>
    have hk : k ∈ (Tree.node l k r).inorder := by simp [Tree.inorder]
    have band := List.mem_range'_1.mp (perm.mem_iff.mp (List.mem_append_left _ hk))
    let i : Fin (n+1) := ⟨k-c, by omega⟩
    have ke : c+i.val = k := by dsimp [i]; omega
    have notIn : k ∉ lowWord ss := fun h =>
      (List.nodup_append.mp (perm.nodup_iff.mpr (List.nodup_range' _))).2.2 k hk k h rfl
    obtain ⟨u, v, rfl, lo, hi⟩ := split_forest k ss proper (cross k hk) notIn
    have ⟨lu, rv⟩ := (proper_append u v).mp proper
    rw [lowWord_append] at perm av
    obtain ⟨lv, hv, _, _⟩ := List.triplewise_append.mp av
    obtain ⟨la, rcons, lr⟩ := List.pairwise_append.mp asc
    obtain ⟨kr, ra⟩ := List.pairwise_cons.mp rcons
    have lb : ∀ x ∈ l.inorder ++ lowWord u, x < c+i := by
      rw [ke]
      exact fun x h => (List.mem_append.mp h).elim (fun hx => lr x hx k (.head _)) (lo x)
    have rb : ∀ x ∈ r.inorder ++ lowWord v, c+i < x := by
      rw [ke]
      exact fun x h => (List.mem_append.mp h).elim (kr x) (hi x)
    have ex : i.val+(n-i.val)+1 = n+1 := by omega
    have sep := (rearrange l.inorder r.inorder (lowWord u) (lowWord v) k).symm.trans perm
    rw [← ex, ← ke] at sep
    obtain ⟨lp, rp⟩ := (perm_pivot _ _ _ _ _ lb rb).mp sep
    have cl : Cross l u := fun x hx =>
      (List.pairwise_append.mp (lowWord_append u v ▸
        cross x (List.mem_append_left _ hx))).1
    have cr : Cross r v := fun x hx =>
      (List.pairwise_append.mp (lowWord_append u v ▸
        cross x (List.mem_append_right _ (.tail _ hx)))).2.1
    refine ⟨⟨i, ⟨(l, u), lp, la, lv, lu, cl⟩, ⟨(r, v), rp, ra, hv, rv, cr⟩⟩, ?_⟩
    apply Subtype.ext ∘ Subtype.ext
    change (Tree.node l (c+i.val) r, u ++ v) = _
    rw [ke]

private lemma fork_injective (c n : ℕ) : Function.Injective (@forkHead c n) := by
  rintro ⟨i, l, r⟩ ⟨j, t, u⟩ h
  have hs := congrArg (fun p : OpenNode c (n+1) => p.val.val) h
  change (Tree.node l.val.1 (c+i.val) r.val.1, l.val.2 ++ r.val.2) =
    (Tree.node t.val.1 (c+j.val) u.val.1, t.val.2 ++ u.val.2) at hs
  obtain ⟨heads, tails⟩ := Prod.mk.inj hs
  obtain ⟨hl, hk, hr⟩ := Tree.node.inj heads
  obtain rfl : i = j := Fin.ext (Nat.add_left_cancel hk)
  have lo {a : Head c i} : Below (c+i) a.val.2 := fun _ h =>
    (List.mem_range'_1.mp (a.property.1.mem_iff.mp (List.mem_append_right _ h))).2
  have hi {a : Head (c+i+1) (n-i)} : Above (c+i) a.val.2 := fun _ h =>
    (List.mem_range'_1.mp (a.property.1.mem_iff.mp (List.mem_append_right _ h))).1
  have eq := filter_forest (c+i) _ _ l.property.2.2.2.1 r.property.2.2.2.1 lo hi
  rw [tails, filter_forest (c+i) _ _ t.property.2.2.2.1 u.property.2.2.2.1 lo hi] at eq
  rw [← eq] at tails
  exact congrArg (Sigma.mk i) (Prod.ext (Subtype.ext (Prod.ext hl eq.symm))
    (Subtype.ext (Prod.ext hr (List.append_cancel_left tails))))

noncomputable def forkEquiv (c n : ℕ) : Fork c n ≃ OpenNode c (n+1) :=
  Equiv.ofBijective forkHead ⟨fork_injective c n, fork_surjective c n⟩

end StackSingleGroupEquiv
