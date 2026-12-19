-- Lean 4.19.0, core only. SI except where scaled explicitly.
-- T in millikelvin. q = num / den W per square metre per face.
def num (t : Nat) := 85 * 5670374419 * (t^4 - 2725^4)
def den : Nat := 100 * 10^17 * 10^12
def brackets (t faces lo hi : Nat) : Prop :=
  lo * faces * num t < 10^6 * den ∧ 10^6 * den < hi * faces * num t
theorem warm : brackets 350000 2 691 692 := by unfold brackets; decide
theorem cold : brackets 4200 2 40518093839 40518093840 := by unfold brackets; decide
theorem hot : brackets 1500000 2 2 3 := by unfold brackets; decide
-- Least inventory reaching 47 TW, power per object in 0.1 mW.
def countAt (p : Nat) := (47 * 10^16 + p - 1) / p
-- 10^16 GeV/c² rounded to 1782662 * 10^-17 kg.
def kgFloor (p : Nat) := countAt p * 1782662 / 10^17
theorem highRate : kgFloor 453000 = 18 := by decide
theorem lowRate : kgFloor 323 = 25939 := by decide
-- Half of one kg rest energy. 0.693 < ln 2 < 0.694 assumed.
def energyScaled := 299792458^2 * 10^29 * 10 * 1000
def costScaled (l : Nat) := 2 * 1380649 * 42 * l
theorem coldErase :
  10^39 * costScaled 694 < energyScaled ∧
  energyScaled < 2 * 10^39 * costScaled 693 := by decide
theorem doubleFace (a q : Nat) : (2*a)*q = 2*(a*q) := Nat.mul_assoc _ _ _
