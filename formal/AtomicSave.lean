import Init

/- Abstract model: the destination is the only visible state. A staged write,
   flush or replace failure leaves the destination unchanged. Successful atomic
   same-filesystem replacement publishes the complete staged payload.
   Assumes no concurrent writers and atomic os.replace semantics; this does
   not prove filesystem crash durability or the Python implementation. -/
namespace TaskFlow

inductive Outcome where
  | backupFailed
  | writeFailed
  | flushFailed
  | replaceFailed
  | committed
  deriving DecidableEq, Repr

def save {α : Type} (old : Option α) (new : α) (outcome : Outcome) : Option α × Bool :=
  match outcome with
  | .committed => (some new, true)
  | _ => (old, false)

theorem rejected_save_preserves_destination {α : Type} (old : Option α) (new : α)
    (outcome : Outcome) (h : (save old new outcome).2 = false) :
    (save old new outcome).1 = old := by
  cases outcome <;> simp [save] at h ⊢

theorem acknowledged_save_publishes_new {α : Type} (old : Option α) (new : α)
    (outcome : Outcome) (h : (save old new outcome).2 = true) :
    (save old new outcome).1 = some new := by
  cases outcome <;> simp [save] at h ⊢

theorem no_partial_destination {α : Type} (old : Option α) (new : α)
    (outcome : Outcome) :
    (save old new outcome).1 = old ∨ (save old new outcome).1 = some new := by
  cases outcome <;> simp [save]

theorem failed_first_save_leaves_absent {α : Type} (new : α)
    (outcome : Outcome) (h : (save none new outcome).2 = false) :
    (save none new outcome).1 = none :=
  rejected_save_preserves_destination none new outcome h

end TaskFlow
#print axioms TaskFlow.rejected_save_preserves_destination
#print axioms TaskFlow.acknowledged_save_publishes_new
#print axioms TaskFlow.no_partial_destination
#print axioms TaskFlow.failed_first_save_leaves_absent
