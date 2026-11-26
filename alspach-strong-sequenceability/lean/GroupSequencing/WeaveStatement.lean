import GroupSequencing.KernelBlocksStatement

namespace GroupSequencing

def interleave {G : Type*} (stages : List (List G × G)) (tail : List G) : List G :=
  stages.foldr (fun stage rest => stage.1 ++ stage.2 :: rest) tail

/-- Projected separator steps form an open path. Every inserted block is an
open path in the kernel. The full ordered list is then an open path. -/
def WeaveStatement : Prop :=
  ∀ {G Q : Type} [AddCommGroup G] [AddCommGroup Q] (f : G →+ Q)
    (stages : List (List G × G)) (tail : List G),
    OpenPath (stages.map (fun a => f a.2)) →
    (∀ a ∈ stages, OpenPath a.1 ∧ ∀ x ∈ a.1, f x = 0) →
    OpenPath tail → (∀ x ∈ tail, f x = 0) →
    OpenPath (interleave stages tail)

end GroupSequencing
