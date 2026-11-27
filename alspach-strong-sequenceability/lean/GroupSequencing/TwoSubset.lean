import GroupSequencing.TwoSubsetStatement

namespace GroupSequencing

theorem twoSubset : TwoSubsetStatement := by
  intro G _ base first second hb₁ hb₂ h₁₂ z z' h
  rcases base with ⟨b₁, b₂⟩
  rcases first with ⟨u₁, u₂⟩
  rcases second with ⟨v₁, v₂⟩
  rcases z with ⟨x, y⟩
  rcases z' with ⟨x', y'⟩
  have hx := congrArg (fun w : G × G => w.1) h
  have hy := congrArg (fun w : G × G => w.2) h
  clear h
  cases b₁ <;> cases b₂ <;> cases u₁ <;> cases u₂ <;> cases v₁ <;> cases v₂ <;>
    simp [subsetPivotRow] at hb₁ hb₂ h₁₂ hx hy ⊢ <;>
    subst_vars <;> simp_all

#print axioms twoSubset

end GroupSequencing
