import StackSlotHeads
import StackMarkedShape

namespace StackSingleGroupEquiv

open StackSlots StackMarkedShape StackLayouts
open StackDecorations (lowCount)
open StackGroups (lowWord)

private abbrev Branch (n : ℕ) := {b : MarkedBranch // lowCount (branchShape b) = n}

private abbrev MarkedFork (n : ℕ) := Σ i : Fin (n+1), Branch i × Branch (n-i)

private def joinFork (b : Bool) (p : MarkedFork n) : Branch (n+1) :=
  ⟨.node b p.2.1.val p.2.2.val, by
    simp only [branchShape, lowCount, p.2.1.property, p.2.2.property]
    have := p.1.isLt
    omega⟩

private def branchEquiv (n : ℕ) : Bool × MarkedFork n ≃ Branch (n+1) where
  toFun p := joinFork p.1 p.2
  invFun
    | ⟨.empty, h⟩ => by simp [branchShape, lowCount] at h
    | ⟨.node b l r, h⟩ => by
      simp only [branchShape, lowCount, Nat.add_right_cancel_iff] at h
      exact (b, ⟨⟨lowCount (branchShape l), by omega⟩, ⟨l, rfl⟩,
        ⟨r, by change lowCount (branchShape r) = n - lowCount (branchShape l); omega⟩⟩)
  left_inv := by
    rintro ⟨b, ⟨⟨i, hi⟩, ⟨l, hl⟩, ⟨r, hr⟩⟩⟩
    change lowCount (branchShape l) = i at hl
    subst i
    rfl
  right_inv := by
    rintro ⟨b, hb⟩
    cases b with
    | empty => simp [branchShape, lowCount] at hb
    | node => rfl

private def zeroBranch : Unit ≃ Branch 0 where
  toFun _ := ⟨.empty, rfl⟩
  invFun _ := ()
  left_inv _ := rfl
  right_inv := by
    rintro ⟨b, hb⟩
    cases b with
    | empty => rfl
    | node => simp [branchShape, lowCount] at hb

private structure Model (c n : ℕ) where
  decode : Branch n ≃ Head c n
  spec : ∀ b, (decode b).val.2.length = (branchBits b.val).count true ∧
    (rootCut b.val = true ↔ (decode b).val.1 = .empty)

private def forkModel (c n : ℕ) (rec : ∀ d < n+1, ∀ a, Model a d) :
    MarkedFork n ≃ Fork c n :=
  Equiv.sigmaCongrRight fun i =>
    (rec i i.isLt c).decode.prodCongr (rec (n-i) (by omega) (c+i+1)).decode

private lemma fork_cuts (c n : ℕ) (rec : ∀ d < n+1, ∀ a, Model a d) (p : MarkedFork n) :
    (forkHead (forkModel c n rec p)).val.val.2.length =
      (branchBits p.2.1.val ++ branchBits p.2.2.val).count true := by
  obtain ⟨i, l, r⟩ := p
  change (((rec i i.isLt c).decode l).val.2 ++
    ((rec (n-i) (by omega) (c+i+1)).decode r).val.2).length = _
  rw [List.length_append, ((rec i i.isLt c).spec l).1,
    ((rec (n-i) (by omega) (c+i+1)).spec r).1, List.count_append]

private noncomputable def succModel (c n : ℕ) (rec : ∀ d < n+1, ∀ a, Model a d) :
    Model c (n+1) := by
  let f := (forkModel c n rec).trans (forkEquiv c n)
  refine ⟨(branchEquiv n).symm.trans (((Equiv.refl Bool).prodCongr f).trans (tagEquiv c n)), ?_⟩
  intro b
  obtain ⟨⟨bit, p⟩, rfl⟩ := (branchEquiv n).surjective b
  simp only [Equiv.trans_apply, Equiv.symm_apply_apply]
  let t := forkHead (forkModel c n rec p)
  change (tag (bit, t)).val.2.length = (branchBits (joinFork bit p).val).count true ∧
    (rootCut (joinFork bit p).val = true ↔ (tag (bit, t)).val.1 = .empty)
  constructor
  · rw [tag_length]
    change t.val.val.2.length + bit.toNat = _
    rw [show t.val.val.2.length = _ from fork_cuts c n rec p]
    cases bit <;> simp [joinFork, branchBits, Nat.add_comm]
  · cases bit <;> simp [joinFork, rootCut, tag, emptyHead, t.property]

/-- Decode each subtree using its interval of inorder ranks. At a cut, close
the component and put the completed slot in front of its descendants. -/
private noncomputable def model (c n : ℕ) : Model c n := by
  induction n using Nat.strongRecOn generalizing c with
  | ind n rec =>
    cases n with
    | zero =>
      refine ⟨zeroBranch.symm.trans (zeroHead c), ?_⟩
      intro b
      obtain ⟨⟨⟩, rfl⟩ := zeroBranch.surjective b
      exact ⟨rfl, fun _ => rfl, fun _ => rfl⟩
    | succ n => exact succModel c n rec

private abbrev Slots (n : ℕ) := {m : MarkedSlots // nodes m = n}

private def rootSlots (n : ℕ) : Slots n ≃ {b : Branch n // rootCut b.val = true} where
  toFun m := ⟨⟨m.val.val, m.property⟩, m.val.property⟩
  invFun b := ⟨⟨b.val.val, b.property⟩, b.val.property⟩
  left_inv _ := rfl
  right_inv _ := rfl

private noncomputable def decode (c n : ℕ) : Slots n ≃ Run c n :=
  let m := model c n
  (rootSlots n).trans ((m.decode.subtypeEquiv (fun b => (m.spec b).2)).trans
    (emptyHeadEquiv c n).symm)

private lemma decode_length (c n : ℕ) (m : Slots n) :
    (decode c n m).val.length = blocks m.val :=
  ((model c n).spec ((rootSlots n) m).val).1

/-- Restrict the inorder bijection to the prescribed number of occupied slots. -/
noncomputable def nonemptyGroupEquiv (c r l : ℕ) :
    {p : Run c l // p.val.length = r} ≃ {m : MarkedSlots // nodes m = l ∧ blocks m = r} :=
  ((decode c l).subtypeEquiv
    (fun m => by rw [decode_length])).symm.trans (Equiv.subtypeSubtypeEquivSubtypeInter _ _)

end StackSingleGroupEquiv
