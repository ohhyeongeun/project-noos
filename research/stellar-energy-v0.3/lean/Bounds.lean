import Std
import Std.Tactic

/-! Natural-number, conservative fixed-unit formalization. Theorems constrain
an abstract feasible allocation, not empirical validity or floating-point simulation.
No axioms/sorry; only Lean core/Std. Inputs are assumed nonnegative Nat. -/
namespace Stellar

def cap (a b c d e : Nat) : Nat := min a (min b (min c (min d e)))

theorem cap_first (a b c d e : Nat) : cap a b c d e ≤ a :=
  Nat.min_le_left _ _

theorem cap_second (a b c d e : Nat) : cap a b c d e ≤ b :=
  Nat.le_trans (Nat.min_le_right _ _) (Nat.min_le_left _ _)

theorem cap_third (a b c d e : Nat) : cap a b c d e ≤ c :=
  Nat.le_trans (Nat.min_le_right _ _) (Nat.le_trans (Nat.min_le_right _ _) (Nat.min_le_left _ _))

theorem cap_fourth (a b c d e : Nat) : cap a b c d e ≤ d :=
  Nat.le_trans (Nat.min_le_right _ _) (Nat.le_trans (Nat.min_le_right _ _) (Nat.le_trans (Nat.min_le_right _ _) (Nat.min_le_left _ _)))

theorem cap_fifth (a b c d e : Nat) : cap a b c d e ≤ e :=
  Nat.le_trans (Nat.min_le_right _ _) (Nat.le_trans (Nat.min_le_right _ _) (Nat.le_trans (Nat.min_le_right _ _) (Nat.min_le_right _ _)))

theorem feasible_le_cap (x a b c d e : Nat)
    (ha : x ≤ a) (hb : x ≤ b) (hc : x ≤ c) (hd : x ≤ d) (he : x ≤ e) :
    x ≤ cap a b c d e := by
  unfold cap
  exact Nat.le_min.mpr ⟨ha, Nat.le_min.mpr ⟨hb, Nat.le_min.mpr ⟨hc, Nat.le_min.mpr ⟨hd, he⟩⟩⟩⟩

theorem cap_mono (a b c d e A B C D E : Nat)
    (ha : a ≤ A) (hb : b ≤ B) (hc : c ≤ C) (hd : d ≤ D) (he : e ≤ E) :
    cap a b c d e ≤ cap A B C D E :=
  feasible_le_cap _ _ _ _ _ _
    (Nat.le_trans (cap_first a b c d e) ha)
    (Nat.le_trans (cap_second a b c d e) hb)
    (Nat.le_trans (cap_third a b c d e) hc)
    (Nat.le_trans (cap_fourth a b c d e) hd)
    (Nat.le_trans (cap_fifth a b c d e) he)

-- End-year stock cannot exceed ceiling if additions respect available headroom.
theorem stock_ceiling (surviving additions ceiling : Nat)
    (hs : surviving ≤ ceiling) (ha : additions ≤ ceiling - surviving) :
    surviving + additions ≤ ceiling := by omega

-- If a feasible stock has enough accumulated virgin mass and recovered mass is
-- bounded by retired mass, the next stock still respects mass conservation.
theorem mass_conservation (old retired recycled addition virgin used : Nat)
    (hr : retired ≤ old) (hc : recycled ≤ retired) (ho : old ≤ used)
    (ha : addition ≤ recycled + virgin) :
    old - retired + addition ≤ used + virgin := by omega

theorem virgin_budget (used virgin budget : Nat)
    (hu : used ≤ budget) (hv : virgin ≤ budget - used) :
    used + virgin ≤ budget := by omega

-- Per-device budget, in any consistent integer units; no claim about consciousness.
theorem per_device_energy (n p budget : Nat) (h : n * p ≤ budget)
    (hp : 0 < p) : n ≤ budget / p :=
  (Nat.le_div_iff_mul_le hp).2 h

-- Cross-multiplied solar efficiency and capture fractions are each ≤ 1.
theorem stellar_ceiling (out lum f eta D : Nat)
    (h : out * (D*D) ≤ lum * (f*eta)) (hf : f ≤ D) (he : eta ≤ D) :
    out * (D*D) ≤ lum * (D*D) :=
  Nat.le_trans h (Nat.mul_le_mul_left lum (Nat.mul_le_mul hf he))

-- Exact rational arithmetic checks: 50% net conversion, 1 GW, 86400 seconds.
-- 1.92 g is insufficient; 1.93 g is sufficient. Units: milligrams.
theorem oneGW_min_fuel : 1920 * 299792458^2 < 2 * 1000000000 * 86400 * 1000000 := by decide
theorem oneGW_max_fuel : 2 * 1000000000 * 86400 * 1000000 ≤ 1930 * 299792458^2 := by decide

-- 1% stellar light captured, 30% net conversion: integer watts.
theorem solar_one_percent :
    382800000000000000000000000 * 3 = 1148400000000000000000000 * 1000 := by decide

-- 10% of Mercury and at least 12 grams per W gives upper bound < 3e24 W.
theorem fixed_mass_excludes_three_yottawatt :
    33010000000000000000000 * 1000 < 3000000000000000000000000 * 12 := by decide

#print axioms feasible_le_cap
#print axioms cap_mono
#print axioms stock_ceiling
#print axioms mass_conservation
#print axioms virgin_budget
#print axioms per_device_energy
#print axioms stellar_ceiling
#print axioms solar_one_percent
#print axioms fixed_mass_excludes_three_yottawatt
end Stellar
