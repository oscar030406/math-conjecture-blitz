import GroupSequencing.WeaveStatement

namespace GroupSequencing

variable {G Q : Type*} [AddCommGroup G] [AddCommGroup Q]

private theorem open_interval {w b : List G} (hw : OpenPath w) (hi : b <:+: w) (hb : b ≠ []) :
    b.sum ≠ 0 := by
  obtain ⟨u, v, h⟩ := hi
  exact hw u b v h.symm hb

omit [AddCommGroup G] in
/-- An interval avoiding a given separator lies entirely to one side of it. -/
private theorem interval_avoiding {w l r : List G} {a : G} (h : w <:+: l ++ a :: r)
    (ha : a ∉ w) (hw : w ≠ []) : w <:+: l ∨ w <:+: r := by
  rcases List.infix_append_iff_ne_nil.mp h with h | h | ⟨s, t, _, ht, rfl, _, hp⟩
  · exact Or.inl h
  · rcases List.infix_cons_iff.mp h with hp | hi
    · obtain ⟨t, rfl, _⟩ := (List.prefix_cons_iff.mp hp).resolve_left hw
      exact (ha (by simp)).elim
    · exact Or.inr hi
  · obtain ⟨t', rfl, _⟩ := (List.prefix_cons_iff.mp hp).resolve_left ht
    exact (ha (by simp)).elim

private def visible [DecidableEq Q] (f : G →+ Q) (w : List G) : List Q :=
  (w.map f).filter (· ≠ 0)

private theorem visible_nil_iff [DecidableEq Q] (f : G →+ Q) (w : List G) :
    visible f w = [] ↔ ∀ x ∈ w, f x = 0 := by simp [visible]

private theorem visible_sum [DecidableEq Q] (f : G →+ Q) (w : List G) :
    (visible f w).sum = f w.sum := by
  induction w with
  | nil => simp [visible]
  | cons x w ih =>
    by_cases hx : f x = 0 <;> simpa [visible, List.filter_cons, hx] using ih

private theorem visible_interleave [DecidableEq Q] (f : G →+ Q)
    (stages : List (List G × G)) (tail : List G)
    (hsep : ∀ a ∈ stages, f a.2 ≠ 0) (hk : ∀ a ∈ stages, ∀ x ∈ a.1, f x = 0)
    (ht : ∀ x ∈ tail, f x = 0) :
    visible f (interleave stages tail) = stages.map (fun a => f a.2) := by
  induction stages with
  | nil => exact (visible_nil_iff f tail).mpr ht
  | cons a rest ih =>
    have ha := (visible_nil_iff f a.1).mpr (hk a (by simp))
    have hs := hsep a (by simp)
    have hr := ih (fun z hz => hsep z (by simp [hz])) (fun z hz => hk z (by simp [hz]))
    change visible f (a.1 ++ a.2 :: interleave rest tail) = f a.2 :: _
    unfold visible at ha hr ⊢
    rw [List.map_append, List.filter_append, ha, List.nil_append, List.map_cons,
      List.filter_cons_of_pos (by simpa using hs), hr]

private theorem kernel_interval (f : G →+ Q) (stages : List (List G × G)) (tail b : List G)
    (hsep : ∀ a ∈ stages, f a.2 ≠ 0) (hblocks : ∀ a ∈ stages, OpenPath a.1)
    (ht : OpenPath tail) (hb : b ≠ []) (hk : ∀ x ∈ b, f x = 0)
    (hi : b <:+: interleave stages tail) : b.sum ≠ 0 := by
  induction stages with
  | nil => exact open_interval ht hi hb
  | cons a rest ih =>
    have ha : a.2 ∉ b := fun h => hsep a (by simp) (hk _ h)
    rcases interval_avoiding (l := a.1) (r := interleave rest tail) hi ha hb with h | h
    · exact open_interval (hblocks a (by simp)) h hb
    · exact ih (fun z hz => hsep z (by simp [hz])) (fun z hz => hblocks z (by simp [hz])) h

theorem weaveOpenPath : WeaveStatement := by
  classical
  intro G Q _ _ f stages tail hp hblocks ht htail
  have hsep : ∀ a ∈ stages, f a.2 ≠ 0 := by
    intro a ha
    have hm := List.mem_map_of_mem (f := fun z : List G × G => f z.2) ha
    obtain ⟨u, v, he⟩ := List.append_of_mem hm
    have hx := hp u [f a.2] v (by simpa using he) (by simp)
    simpa using hx
  intro u b v he hb hz
  have hi : b <:+: interleave stages tail := ⟨u, v, he.symm⟩
  by_cases hempty : visible f b = []
  · exact kernel_interval f stages tail b hsep (fun a ha => (hblocks a ha).1) ht hb
      ((visible_nil_iff f b).mp hempty) hi hz
  · have hproj : visible f b <:+: visible f (interleave stages tail) := (hi.map f).filter _
    rw [visible_interleave f stages tail hsep (fun a ha => (hblocks a ha).2) htail] at hproj
    apply open_interval hp hproj hempty
    simp [visible_sum, hz]

#print axioms weaveOpenPath

end GroupSequencing
