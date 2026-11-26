import Mathlib.Basic.Finite.Sigma
import Mathlib.Basic.Finite.Sum
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Combinatorics.Enumerative.Schroder
import Mathlib.Data.Fintype.Sigma
import Mathlib.Data.Fintype.Sum
import StackDecorations

/-! The final, size-preserving bijection. A low letter gives a binary node.
Each list on an external leaf contains the high subtrees attached there. -/

namespace CyclicStack.Schroeder

open StackDecorations (Low)

inductive Tree where
  | tip
  | unary (child : Tree)
  | binary (left right : Tree)
  deriving DecidableEq

def Tree.weight : Tree → ℕ
  | .tip => 0
  | .unary t => t.weight + 1
  | .binary l r => l.weight + r.weight + 1

inductive Bud where
  | stop
  | more (first : Bud) (side : Low (List Bud))

abbrev Code := Low (List Bud)

mutual
  def Code.weight : Code → ℕ
    | .tip d => childWeight d
    | .fork l r => Code.weight l + Code.weight r + 1
  def childWeight : List Bud → ℕ
    | [] => 0
    | u :: d => u.weight + childWeight d
  def Bud.weight : Bud → ℕ
    | .stop => 1
    | .more u g => u.weight + Code.weight g + 1
end

/-- Reading down the right branch encodes one high subtree and the remaining list. -/
def split : Code → Bud × List Bud
  | .tip d => (.stop, d)
  | .fork g rest =>
    let (u, d) := split rest
    (.more u g, d)

def join : Bud → List Bud → Code
  | .stop, d => .tip d
  | .more u g, d => .fork g (join u d)

lemma split_join : ∀ (u : Bud) (d : List Bud), split (join u d) = (u, d)
  | .stop, _ => rfl
  | .more u g, d => by simp [join, split, split_join u d]

lemma join_split : ∀ g : Code, join (split g).1 (split g).2 = g
  | .tip _ => rfl
  | .fork g r => congrArg (Low.fork g) (join_split r)

lemma join_weight : ∀ (u : Bud) (d : List Bud),
    Code.weight (join u d) + 1 = u.weight + childWeight d
  | .stop, d => by simp [join, Code.weight, Bud.weight, Nat.add_comm]
  | .more u g, d => by
    have e := join_weight u d
    simp only [join, Code.weight, Bud.weight]
    omega

def encode : Code → Tree
  | .fork l r => .binary (encode l) (encode r)
  | .tip [] => .tip
  | .tip (u :: d) => .unary (encode (join u d))
termination_by g => Code.weight g
decreasing_by
  · simp [Code.weight]
  · simp [Code.weight]
  · change (join _ _).weight < _ + _
    have := join_weight u d
    omega

def decode : Tree → Code
  | .tip => .tip []
  | .binary l r => .fork (decode l) (decode r)
  | .unary t =>
    let p := split (decode t)
    .tip (p.1 :: p.2)

/-- Every Schröder tree, including a tree with only unary nodes, reconstructs. -/
theorem encode_decode (t : Tree) : encode (decode t) = t := by
  induction t with
  | tip => rw [decode, encode]
  | unary t ih => simp only [decode, encode, join_split, ih]
  | binary l r il ir => simp only [decode, encode, il, ir]

/-- The inverse retains the order of all high subtrees at the low leaves. -/
theorem decode_encode (g : Code) : decode (encode g) = g := by
  fun_induction encode g with
  | case1 l r il ir => simp only [decode, il, ir]
  | case2 => rfl
  | case3 u d ih => simp only [decode, ih, split_join]

/-- The number of low and high letters equals the number of nonterminal nodes. -/
theorem encode_weight (g : Code) : (encode g).weight = Code.weight g := by
  fun_induction encode g with
  | case1 l r il ir => simp only [Tree.weight, Code.weight, il, ir]
  | case2 => rfl
  | case3 u d ih => simpa only [Tree.weight, ih, Code.weight, childWeight] using join_weight u d

abbrev Layer (n : ℕ) := {t : Tree // t.weight = n}

/-- Restrict encoding and decoding to objects of the same weight. -/
def codeEquivTree (n : ℕ) : {g : Code // Code.weight g = n} ≃ Layer n :=
  (Equiv.mk encode decode decode_encode encode_decode).subtypeEquiv
    (fun g => by simp only [Equiv.coe_fn_mk, encode_weight])

private def zeroLayer : Layer 0 ≃ Unit where
  toFun _ := ()
  invFun _ := ⟨.tip, rfl⟩
  left_inv := by
    rintro ⟨t,h⟩
    apply Subtype.ext
    change Tree.tip = t
    cases t <;> simp_all [Tree.weight]
  right_inv _ := rfl

private def branches (n : ℕ) : Layer (n+1) ≃
    Layer n ⊕ (Σ i : Fin (n+1), Layer i.val × Layer (n-i.val)) where
  toFun
    | ⟨.tip,h⟩ => False.elim (by simp [Tree.weight] at h)
    | ⟨.unary t,h⟩ => .inl ⟨t, by simpa [Tree.weight] using h⟩
    | ⟨.binary l r,h⟩ => .inr ⟨⟨l.weight, by simp [Tree.weight] at h; omega⟩,
        ⟨l, rfl⟩, ⟨r, by change r.weight = n - l.weight; simp [Tree.weight] at h; omega⟩⟩
  invFun
    | .inl ⟨t,h⟩ => ⟨.unary t, by simp [Tree.weight, h]⟩
    | .inr ⟨i, ⟨l, hl⟩, ⟨r, hr⟩⟩ =>
      ⟨.binary l r, by simp [Tree.weight, hl, hr]; omega⟩
  left_inv := by
    rintro ⟨t,h⟩
    cases t with
    | tip => simp [Tree.weight] at h
    | unary _ => rfl
    | binary _ _ => rfl
  right_inv := by
    rintro (⟨t,h⟩ | ⟨⟨i,hi⟩, ⟨l,hl⟩, ⟨r,hr⟩⟩)
    · rfl
    · change l.weight = i at hl
      subst i
      rfl

private lemma finite_layer (n : ℕ) : Finite (Layer n) := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    cases n with
    | zero => exact Finite.of_equiv Unit zeroLayer.symm
    | succ n =>
      have := ih n (by omega)
      let (i : Fin (n+1)) : Finite (Layer i.val × Layer (n-i.val)) := by
        have := ih i.val i.isLt
        have := ih (n-i.val) (by omega)
        exact inferInstance
      exact Finite.of_equiv _ (branches n).symm

theorem card_tree (n : ℕ) : Nat.card (Layer n) = Nat.largeSchroder n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    cases n with
    | zero => simpa using Nat.card_congr zeroLayer
    | succ n =>
      let (k : ℕ) := finite_layer k
      rw [Nat.card_congr (branches n), Nat.card_sum, Nat.card_sigma, Nat.largeSchroder]
      congr 1
      · exact ih n (by omega)
      · apply Finset.sum_congr rfl
        intro i _
        rw [Nat.card_prod, ih i.val i.isLt, ih (n-i.val) (by omega)]

end CyclicStack.Schroeder
