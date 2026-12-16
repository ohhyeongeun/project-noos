import Std

namespace Noos

/-- All fields are exact nonnegative integers in a common unit for this row. -/
structure Row where
  budget : Nat
  reserve : Nat
  perBundle : Nat
  deriving Repr

def Fits (r : Row) (n : Nat) : Prop :=
  r.reserve + n * r.perBundle ≤ r.budget

instance (r : Row) (n : Nat) : Decidable (Fits r n) :=
  inferInstanceAs (Decidable (r.reserve + n * r.perBundle ≤ r.budget))

def Feasible : List Row → Nat → Prop
  | [], _ => True
  | r :: rs, n => Fits r n ∧ Feasible rs n

instance decideFeasible (rs : List Row) (n : Nat) : Decidable (Feasible rs n) :=
  match rs with
  | [] => isTrue True.intro
  | r :: rest =>
    letI := decideFeasible rest n
    inferInstanceAs (Decidable (Fits r n ∧ Feasible rest n))

theorem fits_mono {r : Row} {a b : Nat} (hab : a ≤ b) (hb : Fits r b) : Fits r a :=
  Nat.le_trans (Nat.add_le_add_left (Nat.mul_le_mul_right r.perBundle hab) r.reserve) hb

theorem feasible_mono {rs : List Row} {a b : Nat} (hab : a ≤ b)
    (hb : Feasible rs b) : Feasible rs a := by
  induction rs with
  | nil => trivial
  | cons r rest ih =>
    exact ⟨fits_mono hab hb.1, ih hb.2⟩

/-- Every positive-cost row contributes a quotient ceiling; a zero-cost
row requires only that its fixed reserve fits. -/
theorem fits_iff_quotient (r : Row) (n : Nat) :
    Fits r n ↔ r.reserve ≤ r.budget ∧
      (0 < r.perBundle → n ≤ (r.budget - r.reserve) / r.perBundle) := by
  constructor
  · intro h
    unfold Fits at h
    refine ⟨by omega, ?_⟩
    intro hp
    apply (Nat.le_div_iff_mul_le hp).2
    omega
  · intro h
    unfold Fits
    by_cases hz : r.perBundle = 0
    · simpa [hz] using h.1
    · have hp : 0 < r.perBundle := Nat.pos_of_ne_zero hz
      have hmul := (Nat.le_div_iff_mul_le hp).1 (h.2 hp)
      obtain ⟨hr, _⟩ := h
      omega

theorem feasible_iff_all_quotients (rs : List Row) (n : Nat) :
    Feasible rs n ↔ ∀ r ∈ rs, r.reserve ≤ r.budget ∧
      (0 < r.perBundle → n ≤ (r.budget - r.reserve) / r.perBundle) := by
  induction rs with
  | nil => simp [Feasible]
  | cons r rest ih =>
    simp only [Feasible, List.mem_cons]
    constructor
    · intro h r' hm
      rcases hm with he | hm
      · subst r'; exact (fits_iff_quotient r n).1 h.1
      · exact (ih.1 h.2) r' hm
    · intro h
      exact ⟨(fits_iff_quotient r n).2 (h r (Or.inl rfl)),
        ih.2 (fun r' hm => h r' (Or.inr hm))⟩

def IsMaximum (rs : List Row) (n : Nat) : Prop :=
  Feasible rs n ∧ ∀ m, Feasible rs m → m ≤ n

/-- Success at n and failure at n+1 suffice because all costs are nonnegative. -/
theorem maximum_of_boundary {rs : List Row} {n : Nat}
    (fits : Feasible rs n) (fails : ¬ Feasible rs (n+1)) : IsMaximum rs n := by
  refine ⟨fits, ?_⟩
  intro m hm
  by_cases h : m ≤ n
  · exact h
  · exfalso
    exact fails (feasible_mono (by omega : n+1 ≤ m) hm)

/-- Resource i fits the nonnegative ratio num/den of a bundle. For den>0,
cross multiplication is exact. -/
def FitsRatio (r : Row) (num den : Nat) : Prop :=
  r.reserve * den + num * r.perBundle ≤ r.budget * den

instance (r : Row) (n d : Nat) : Decidable (FitsRatio r n d) :=
  inferInstanceAs (Decidable (r.reserve*d + n*r.perBundle ≤ r.budget*d))

def FeasibleRatio : List Row → Nat → Nat → Prop
  | [], _, _ => True
  | r :: rs, n, d => FitsRatio r n d ∧ FeasibleRatio rs n d

instance decideFeasibleRatio (rs : List Row) (n d : Nat) : Decidable (FeasibleRatio rs n d) :=
  match rs with
  | [] => isTrue True.intro
  | r :: rest =>
    letI := decideFeasibleRatio rest n d
    inferInstanceAs (Decidable (FitsRatio r n d ∧ FeasibleRatio rest n d))

theorem ratio_row {rs : List Row} {r : Row} {n d : Nat}
    (mem : r ∈ rs) (h : FeasibleRatio rs n d) : FitsRatio r n d := by
  induction rs with
  | nil => simp at mem
  | cons hd tl ih =>
    rcases List.mem_cons.mp mem with he | ht
    · subst r; exact h.1
    · exact ih ht h.2

def IsMaximumRatio (rs : List Row) (a b : Nat) : Prop :=
  0 < b ∧ FeasibleRatio rs a b ∧
    ∀ n d, 0 < d → FeasibleRatio rs n d → n*b ≤ a*d

/-- A feasible rational point with a saturated positive-cost row is optimal. -/
theorem maximum_ratio_of_tight_row {rs : List Row} {r : Row} {a b : Nat}
    (mem : r ∈ rs) (hb : 0 < b) (hc : 0 < r.perBundle)
    (hr : r.reserve ≤ r.budget)
    (tight : a * r.perBundle = (r.budget-r.reserve) * b)
    (fits : FeasibleRatio rs a b) : IsMaximumRatio rs a b := by
  refine ⟨hb, fits, ?_⟩
  intro n d _ hn
  have h := ratio_row mem hn
  unfold FitsRatio at h
  have hbgt : r.budget = r.reserve + (r.budget-r.reserve) := by omega
  rw [hbgt, Nat.add_mul] at h
  have h' : n*r.perBundle ≤ (r.budget-r.reserve)*d := by omega
  apply Nat.le_of_mul_le_mul_right _ hc
  calc
    n*b*r.perBundle = (n*r.perBundle)*b := by ac_rfl
    _ ≤ ((r.budget-r.reserve)*d)*b := Nat.mul_le_mul_right b h'
    _ = ((r.budget-r.reserve)*b)*d := by ac_rfl
    _ = (a*r.perBundle)*d := by rw [← tight]
    _ = a*d*r.perBundle := by ac_rfl

end Noos
