import Mathlib.Logic.Equiv.Basic
import Mathlib.Data.List.Perm.Basic
import Mathlib.Data.List.Pairwise

namespace StackSlotLabels

/-- With e+1 low letters and s+1 slots, the first word marks empty slots and the second
marks cut edges. An r-component tree uses r-1 cuts and occupies r slots. -/
def SlotEdgeMarks (e s : ℕ) := {p : List Bool × List Bool //
  p.1.length = s + 1 ∧ p.2.length = e ∧ p.1.count true + p.2.count true = s}

/-- The first leaf count and the remaining e+1 counts distribute exactly s stars. -/
def LeafCounts (e s : ℕ) := {p : ℕ × List ℕ // p.2.length = e+1 ∧ p.1 + p.2.sum = s}

/-- Runs of stars before, between and after the bars. -/
def runs (word : List Bool) : ℕ × List ℕ :=
  match word with
  | [] => (0, [])
  | true :: t => ((runs t).1+1, (runs t).2)
  | false :: t => (0, (runs t).1 :: (runs t).2)

/-- Write each count as a run of stars, with one bar between successive runs. -/
def symbols (n : ℕ) (ns : List ℕ) : List Bool :=
  match ns with
  | [] => List.replicate n true
  | m :: ms => List.replicate n true ++ false :: symbols m ms

private lemma symbols_succ (n : ℕ) (ns : List ℕ) :
    symbols (n+1) ns = true :: symbols n ns := by
  cases ns <;> simp [symbols, List.replicate_succ]

lemma symbols_runs (w : List Bool) : symbols (runs w).1 (runs w).2 = w := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    cases b <;> simp [runs, symbols, symbols_succ, ih]

lemma runs_replicate (n : ℕ) (w : List Bool) :
    runs (List.replicate n true ++ w) = ((runs w).1+n, (runs w).2) := by
  induction n with
  | zero => simp
  | succ n ih => simp [List.replicate_succ, runs, ih, Nat.add_assoc]

private lemma runs_symbols (n : ℕ) (ns : List ℕ) : runs (symbols n ns) = (n, ns) := by
  induction ns generalizing n with
  | nil => simpa [symbols, runs] using runs_replicate n []
  | cons m ms ih => simp [symbols, runs_replicate, runs, ih]

private lemma stars_bars (w : List Bool) :
    (runs w).1 + (runs w).2.sum = w.count true ∧
    (runs w).2.length + w.count true = w.length := by
  induction w with
  | nil => simp [runs]
  | cons b w ih =>
    cases b <;> simp [runs] at * <;> omega

/-- Concatenate the two mark words and read off all external-leaf counts. -/
def marksEquivLeafCounts (e s : ℕ) : SlotEdgeMarks e s ≃ LeafCounts e s := by
  refine {
    toFun := fun ⟨⟨slots, edges⟩, hs, he, hn⟩ =>
      ⟨runs (slots ++ edges), by
        have h := stars_bars (slots ++ edges)
        simp [hs, he, hn] at h
        exact ⟨by omega, h.1⟩⟩
    invFun := fun ⟨⟨first, tail⟩, ht, hn⟩ => by
      let w := symbols first tail
      have hw := stars_bars w
      change (runs (symbols first tail)).1 + (runs (symbols first tail)).2.sum = _ ∧ _ at hw
      simp only [w, runs_symbols] at hw
      change tail.length = e+1 at ht
      change first + tail.sum = s at hn
      change first + tail.sum = w.count true ∧ tail.length + w.count true = w.length at hw
      have hwlen : w.length = s+1+e := by omega
      refine ⟨(w.take (s+1), w.drop (s+1)), ?_, ?_, ?_⟩
      · simp [hwlen]
      · simp [hwlen]
      · rw [← List.count_append, List.take_append_drop]
        exact hw.1.symm.trans hn
    left_inv := ?_
    right_inv := ?_ }
  · rintro ⟨⟨slots, edges⟩, hs, he, hn⟩
    apply Subtype.ext
    let w := slots ++ edges
    change ((symbols (runs w).1 (runs w).2).take (s+1),
      (symbols (runs w).1 (runs w).2).drop (s+1)) = (slots, edges)
    change slots.length = s+1 at hs
    rw [symbols_runs, ← hs]
    simp [w]
  · rintro ⟨⟨first, tail⟩, ht, hn⟩
    apply Subtype.ext
    let w := symbols first tail
    change runs (w.take (s+1) ++ w.drop (s+1)) = (first, tail)
    dsimp [w]
    rw [List.take_append_drop, runs_symbols]

end StackSlotLabels
