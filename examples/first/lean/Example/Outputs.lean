/-!
# One function for every number, or one for each

The order of the quantifiers changes the theorem. `one_for_all` says that a single function outputs every natural
number; `one_for_each` says only that each natural number is output by some function, which may depend on it. Both
are true, and they are different statements: a reader of the Lean code, or of an English paraphrase, has to notice the
order. No Mathlib: the example builds with Lean alone.
-/

-- Lean alone writes Nat; Mathlib, and the Lean side of the IR statements, write ℕ.
notation "ℕ" => Nat

namespace Example

/-- `g` outputs `n`: there is a step `k` with `g k = n`. -/
def Outputs (g : Nat → Nat) (n : Nat) : Prop := ∃ k, g k = n

/-- One function outputs every natural number (the identity does). -/
theorem one_for_all : ∃ g : Nat → Nat, ∀ n, Outputs g n :=
  ⟨fun k => k, fun n => ⟨n, rfl⟩⟩

/-- Every natural number is output by some function (a constant one). -/
theorem one_for_each : ∀ n, ∃ g : Nat → Nat, Outputs g n :=
  fun n => ⟨fun _ => n, 0, rfl⟩

end Example
