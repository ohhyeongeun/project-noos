import CapacityCore

namespace Noos

-- Ratios in this file count active equivalents, rather than bundles.
-- budget perturbation: {'power_w': Fraction(120000000, 1)}; binding resource: maintenance_kg_s
def single_01_binding : Row := ⟨2000000, 100000, 93⟩
def single_01 : List Row := [⟨120000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_01_binding, ⟨1200000, 5000, 11⟩]
theorem single_01_maximum : IsMaximumRatio single_01 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_01_binding)
  · simp [single_01]
  all_goals decide

#print axioms single_01_maximum

-- budget perturbation: {'power_w': Fraction(180000000, 1)}; binding resource: maintenance_kg_s
def single_02_binding : Row := ⟨2000000, 100000, 93⟩
def single_02 : List Row := [⟨180000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_02_binding, ⟨1200000, 5000, 11⟩]
theorem single_02_maximum : IsMaximumRatio single_02 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_02_binding)
  · simp [single_02]
  all_goals decide

#print axioms single_02_maximum

-- budget perturbation: {'power_w': 240000000}; binding resource: maintenance_kg_s
def single_03_binding : Row := ⟨2000000, 100000, 93⟩
def single_03 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_03_binding, ⟨1200000, 5000, 11⟩]
theorem single_03_maximum : IsMaximumRatio single_03 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_03_binding)
  · simp [single_03]
  all_goals decide

#print axioms single_03_maximum

-- budget perturbation: {'power_w': Fraction(360000000, 1)}; binding resource: maintenance_kg_s
def single_04_binding : Row := ⟨2000000, 100000, 93⟩
def single_04 : List Row := [⟨360000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_04_binding, ⟨1200000, 5000, 11⟩]
theorem single_04_maximum : IsMaximumRatio single_04 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_04_binding)
  · simp [single_04]
  all_goals decide

#print axioms single_04_maximum

-- budget perturbation: {'power_w': 480000000}; binding resource: maintenance_kg_s
def single_05_binding : Row := ⟨2000000, 100000, 93⟩
def single_05 : List Row := [⟨480000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_05_binding, ⟨1200000, 5000, 11⟩]
theorem single_05_maximum : IsMaximumRatio single_05 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_05_binding)
  · simp [single_05]
  all_goals decide

#print axioms single_05_maximum

-- budget perturbation: {'power_w': 960000000}; binding resource: maintenance_kg_s
def single_06_binding : Row := ⟨2000000, 100000, 93⟩
def single_06 : List Row := [⟨960000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_06_binding, ⟨1200000, 5000, 11⟩]
theorem single_06_maximum : IsMaximumRatio single_06 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_06_binding)
  · simp [single_06]
  all_goals decide

#print axioms single_06_maximum

-- budget perturbation: {'material_kg': Fraction(10000000, 1)}; binding resource: maintenance_kg_s
def single_07_binding : Row := ⟨2000000, 100000, 93⟩
def single_07 : List Row := [⟨240000000, 3000000, 860⟩, ⟨20000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_07_binding, ⟨1200000, 5000, 11⟩]
theorem single_07_maximum : IsMaximumRatio single_07 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_07_binding)
  · simp [single_07]
  all_goals decide

#print axioms single_07_maximum

-- budget perturbation: {'material_kg': Fraction(15000000, 1)}; binding resource: maintenance_kg_s
def single_08_binding : Row := ⟨2000000, 100000, 93⟩
def single_08 : List Row := [⟨240000000, 3000000, 860⟩, ⟨30000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_08_binding, ⟨1200000, 5000, 11⟩]
theorem single_08_maximum : IsMaximumRatio single_08 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_08_binding)
  · simp [single_08]
  all_goals decide

#print axioms single_08_maximum

-- budget perturbation: {'material_kg': 20000000}; binding resource: maintenance_kg_s
def single_09_binding : Row := ⟨2000000, 100000, 93⟩
def single_09 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_09_binding, ⟨1200000, 5000, 11⟩]
theorem single_09_maximum : IsMaximumRatio single_09 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_09_binding)
  · simp [single_09]
  all_goals decide

#print axioms single_09_maximum

-- budget perturbation: {'material_kg': Fraction(30000000, 1)}; binding resource: maintenance_kg_s
def single_10_binding : Row := ⟨2000000, 100000, 93⟩
def single_10 : List Row := [⟨240000000, 3000000, 860⟩, ⟨60000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_10_binding, ⟨1200000, 5000, 11⟩]
theorem single_10_maximum : IsMaximumRatio single_10 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_10_binding)
  · simp [single_10]
  all_goals decide

#print axioms single_10_maximum

-- budget perturbation: {'material_kg': 40000000}; binding resource: maintenance_kg_s
def single_11_binding : Row := ⟨2000000, 100000, 93⟩
def single_11 : List Row := [⟨240000000, 3000000, 860⟩, ⟨80000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_11_binding, ⟨1200000, 5000, 11⟩]
theorem single_11_maximum : IsMaximumRatio single_11 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_11_binding)
  · simp [single_11]
  all_goals decide

#print axioms single_11_maximum

-- budget perturbation: {'material_kg': 80000000}; binding resource: maintenance_kg_s
def single_12_binding : Row := ⟨2000000, 100000, 93⟩
def single_12 : List Row := [⟨240000000, 3000000, 860⟩, ⟨160000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_12_binding, ⟨1200000, 5000, 11⟩]
theorem single_12_maximum : IsMaximumRatio single_12 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_12_binding)
  · simp [single_12]
  all_goals decide

#print axioms single_12_maximum

-- budget perturbation: {'memory_bytes': Fraction(50000000000000000, 1)}; binding resource: maintenance_kg_s
def single_13_binding : Row := ⟨2000000, 100000, 93⟩
def single_13 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨50000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_13_binding, ⟨1200000, 5000, 11⟩]
theorem single_13_maximum : IsMaximumRatio single_13 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_13_binding)
  · simp [single_13]
  all_goals decide

#print axioms single_13_maximum

-- budget perturbation: {'memory_bytes': Fraction(75000000000000000, 1)}; binding resource: maintenance_kg_s
def single_14_binding : Row := ⟨2000000, 100000, 93⟩
def single_14 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨75000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_14_binding, ⟨1200000, 5000, 11⟩]
theorem single_14_maximum : IsMaximumRatio single_14 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_14_binding)
  · simp [single_14]
  all_goals decide

#print axioms single_14_maximum

-- budget perturbation: {'memory_bytes': 100000000000000000}; binding resource: maintenance_kg_s
def single_15_binding : Row := ⟨2000000, 100000, 93⟩
def single_15 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_15_binding, ⟨1200000, 5000, 11⟩]
theorem single_15_maximum : IsMaximumRatio single_15 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_15_binding)
  · simp [single_15]
  all_goals decide

#print axioms single_15_maximum

-- budget perturbation: {'memory_bytes': Fraction(150000000000000000, 1)}; binding resource: maintenance_kg_s
def single_16_binding : Row := ⟨2000000, 100000, 93⟩
def single_16 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨150000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_16_binding, ⟨1200000, 5000, 11⟩]
theorem single_16_maximum : IsMaximumRatio single_16 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_16_binding)
  · simp [single_16]
  all_goals decide

#print axioms single_16_maximum

-- budget perturbation: {'memory_bytes': 200000000000000000}; binding resource: maintenance_kg_s
def single_17_binding : Row := ⟨2000000, 100000, 93⟩
def single_17 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨200000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_17_binding, ⟨1200000, 5000, 11⟩]
theorem single_17_maximum : IsMaximumRatio single_17 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_17_binding)
  · simp [single_17]
  all_goals decide

#print axioms single_17_maximum

-- budget perturbation: {'memory_bytes': 400000000000000000}; binding resource: maintenance_kg_s
def single_18_binding : Row := ⟨2000000, 100000, 93⟩
def single_18 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨400000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_18_binding, ⟨1200000, 5000, 11⟩]
theorem single_18_maximum : IsMaximumRatio single_18 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_18_binding)
  · simp [single_18]
  all_goals decide

#print axioms single_18_maximum

-- budget perturbation: {'compute_ops_s': Fraction(100000000000000000000, 1)}; binding resource: maintenance_kg_s
def single_19_binding : Row := ⟨2000000, 100000, 93⟩
def single_19 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨100000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_19_binding, ⟨1200000, 5000, 11⟩]
theorem single_19_maximum : IsMaximumRatio single_19 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_19_binding)
  · simp [single_19]
  all_goals decide

#print axioms single_19_maximum

-- budget perturbation: {'compute_ops_s': Fraction(150000000000000000000, 1)}; binding resource: maintenance_kg_s
def single_20_binding : Row := ⟨2000000, 100000, 93⟩
def single_20 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨150000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_20_binding, ⟨1200000, 5000, 11⟩]
theorem single_20_maximum : IsMaximumRatio single_20 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_20_binding)
  · simp [single_20]
  all_goals decide

#print axioms single_20_maximum

-- budget perturbation: {'compute_ops_s': 200000000000000000000}; binding resource: maintenance_kg_s
def single_21_binding : Row := ⟨2000000, 100000, 93⟩
def single_21 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_21_binding, ⟨1200000, 5000, 11⟩]
theorem single_21_maximum : IsMaximumRatio single_21 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_21_binding)
  · simp [single_21]
  all_goals decide

#print axioms single_21_maximum

-- budget perturbation: {'compute_ops_s': Fraction(300000000000000000000, 1)}; binding resource: maintenance_kg_s
def single_22_binding : Row := ⟨2000000, 100000, 93⟩
def single_22 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨300000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_22_binding, ⟨1200000, 5000, 11⟩]
theorem single_22_maximum : IsMaximumRatio single_22 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_22_binding)
  · simp [single_22]
  all_goals decide

#print axioms single_22_maximum

-- budget perturbation: {'compute_ops_s': 400000000000000000000}; binding resource: maintenance_kg_s
def single_23_binding : Row := ⟨2000000, 100000, 93⟩
def single_23 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨400000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_23_binding, ⟨1200000, 5000, 11⟩]
theorem single_23_maximum : IsMaximumRatio single_23 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_23_binding)
  · simp [single_23]
  all_goals decide

#print axioms single_23_maximum

-- budget perturbation: {'compute_ops_s': 800000000000000000000}; binding resource: maintenance_kg_s
def single_24_binding : Row := ⟨2000000, 100000, 93⟩
def single_24 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨800000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_24_binding, ⟨1200000, 5000, 11⟩]
theorem single_24_maximum : IsMaximumRatio single_24 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_24_binding)
  · simp [single_24]
  all_goals decide

#print axioms single_24_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 40000000000000)}; binding resource: heat_w
def single_25_binding : Row := ⟨413370291011397048549, 120000000000000000000, 34400000000000000⟩
def single_25 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, single_25_binding, ⟨2000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem single_25_maximum : IsMaximumRatio single_25 293370291011397048549 34400000000000000 := by
  apply maximum_ratio_of_tight_row (r := single_25_binding)
  · simp [single_25]
  all_goals decide

#print axioms single_25_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 80000000000000)}; binding resource: heat_w
def single_26_binding : Row := ⟨1240110873034191145647, 240000000000000000000, 68800000000000000⟩
def single_26 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, single_26_binding, ⟨2000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem single_26_maximum : IsMaximumRatio single_26 1000110873034191145647 68800000000000000 := by
  apply maximum_ratio_of_tight_row (r := single_26_binding)
  · simp [single_26]
  all_goals decide

#print axioms single_26_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 20000000000000)}; binding resource: maintenance_kg_s
def single_27_binding : Row := ⟨2000000, 100000, 93⟩
def single_27 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_27_binding, ⟨1200000, 5000, 11⟩]
theorem single_27_maximum : IsMaximumRatio single_27 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_27_binding)
  · simp [single_27]
  all_goals decide

#print axioms single_27_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 40000000000000)}; binding resource: maintenance_kg_s
def single_28_binding : Row := ⟨2000000, 100000, 93⟩
def single_28 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨1240110873034191145647, 120000000000000000000, 34400000000000000⟩, single_28_binding, ⟨1200000, 5000, 11⟩]
theorem single_28_maximum : IsMaximumRatio single_28 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_28_binding)
  · simp [single_28]
  all_goals decide

#print axioms single_28_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 10000000000000)}; binding resource: maintenance_kg_s
def single_29_binding : Row := ⟨2000000, 100000, 93⟩
def single_29 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 30000000000000000000, 8600000000000000⟩, single_29_binding, ⟨1200000, 5000, 11⟩]
theorem single_29_maximum : IsMaximumRatio single_29 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_29_binding)
  · simp [single_29]
  all_goals decide

#print axioms single_29_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 5000000000000)}; binding resource: maintenance_kg_s
def single_30_binding : Row := ⟨2000000, 100000, 93⟩
def single_30 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 15000000000000000000, 4300000000000000⟩, single_30_binding, ⟨1200000, 5000, 11⟩]
theorem single_30_maximum : IsMaximumRatio single_30 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_30_binding)
  · simp [single_30]
  all_goals decide

#print axioms single_30_maximum

-- budget perturbation: {'maintenance_kg_s': Fraction(1, 2)}; binding resource: maintenance_kg_s
def single_31_binding : Row := ⟨1000000, 100000, 93⟩
def single_31 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_31_binding, ⟨1200000, 5000, 11⟩]
theorem single_31_maximum : IsMaximumRatio single_31 300000 31 := by
  apply maximum_ratio_of_tight_row (r := single_31_binding)
  · simp [single_31]
  all_goals decide

#print axioms single_31_maximum

-- budget perturbation: {'maintenance_kg_s': Fraction(3, 4)}; binding resource: maintenance_kg_s
def single_32_binding : Row := ⟨1500000, 100000, 93⟩
def single_32 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_32_binding, ⟨1200000, 5000, 11⟩]
theorem single_32_maximum : IsMaximumRatio single_32 1400000 93 := by
  apply maximum_ratio_of_tight_row (r := single_32_binding)
  · simp [single_32]
  all_goals decide

#print axioms single_32_maximum

-- budget perturbation: {'maintenance_kg_s': 1}; binding resource: maintenance_kg_s
def single_33_binding : Row := ⟨2000000, 100000, 93⟩
def single_33 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_33_binding, ⟨1200000, 5000, 11⟩]
theorem single_33_maximum : IsMaximumRatio single_33 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_33_binding)
  · simp [single_33]
  all_goals decide

#print axioms single_33_maximum

-- budget perturbation: {'maintenance_kg_s': Fraction(3, 2)}; binding resource: heat_w
def single_34_binding : Row := ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩
def single_34 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, single_34_binding, ⟨3000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem single_34_maximum : IsMaximumRatio single_34 353370291011397048549 17200000000000000 := by
  apply maximum_ratio_of_tight_row (r := single_34_binding)
  · simp [single_34]
  all_goals decide

#print axioms single_34_maximum

-- budget perturbation: {'maintenance_kg_s': 2}; binding resource: heat_w
def single_35_binding : Row := ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩
def single_35 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, single_35_binding, ⟨4000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem single_35_maximum : IsMaximumRatio single_35 353370291011397048549 17200000000000000 := by
  apply maximum_ratio_of_tight_row (r := single_35_binding)
  · simp [single_35]
  all_goals decide

#print axioms single_35_maximum

-- budget perturbation: {'maintenance_kg_s': 4}; binding resource: heat_w
def single_36_binding : Row := ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩
def single_36 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, single_36_binding, ⟨8000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem single_36_maximum : IsMaximumRatio single_36 353370291011397048549 17200000000000000 := by
  apply maximum_ratio_of_tight_row (r := single_36_binding)
  · simp [single_36]
  all_goals decide

#print axioms single_36_maximum

-- budget perturbation: {'bio_support_slots': Fraction(30000, 1)}; binding resource: maintenance_kg_s
def single_37_binding : Row := ⟨2000000, 100000, 93⟩
def single_37 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_37_binding, ⟨600000, 5000, 11⟩]
theorem single_37_maximum : IsMaximumRatio single_37 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_37_binding)
  · simp [single_37]
  all_goals decide

#print axioms single_37_maximum

-- budget perturbation: {'bio_support_slots': Fraction(45000, 1)}; binding resource: maintenance_kg_s
def single_38_binding : Row := ⟨2000000, 100000, 93⟩
def single_38 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_38_binding, ⟨900000, 5000, 11⟩]
theorem single_38_maximum : IsMaximumRatio single_38 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_38_binding)
  · simp [single_38]
  all_goals decide

#print axioms single_38_maximum

-- budget perturbation: {'bio_support_slots': 60000}; binding resource: maintenance_kg_s
def single_39_binding : Row := ⟨2000000, 100000, 93⟩
def single_39 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_39_binding, ⟨1200000, 5000, 11⟩]
theorem single_39_maximum : IsMaximumRatio single_39 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_39_binding)
  · simp [single_39]
  all_goals decide

#print axioms single_39_maximum

-- budget perturbation: {'bio_support_slots': Fraction(90000, 1)}; binding resource: maintenance_kg_s
def single_40_binding : Row := ⟨2000000, 100000, 93⟩
def single_40 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_40_binding, ⟨1800000, 5000, 11⟩]
theorem single_40_maximum : IsMaximumRatio single_40 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_40_binding)
  · simp [single_40]
  all_goals decide

#print axioms single_40_maximum

-- budget perturbation: {'bio_support_slots': 120000}; binding resource: maintenance_kg_s
def single_41_binding : Row := ⟨2000000, 100000, 93⟩
def single_41 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_41_binding, ⟨2400000, 5000, 11⟩]
theorem single_41_maximum : IsMaximumRatio single_41 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_41_binding)
  · simp [single_41]
  all_goals decide

#print axioms single_41_maximum

-- budget perturbation: {'bio_support_slots': 240000}; binding resource: maintenance_kg_s
def single_42_binding : Row := ⟨2000000, 100000, 93⟩
def single_42 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, single_42_binding, ⟨4800000, 5000, 11⟩]
theorem single_42_maximum : IsMaximumRatio single_42 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := single_42_binding)
  · simp [single_42]
  all_goals decide

#print axioms single_42_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 40000000000000), 'maintenance_kg_s': Fraction(1, 2)}; binding resource: heat_w
def joint_01_binding : Row := ⟨413370291011397048549, 120000000000000000000, 34400000000000000⟩
def joint_01 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_01_binding, ⟨1000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_01_maximum : IsMaximumRatio joint_01 293370291011397048549 34400000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_01_binding)
  · simp [joint_01]
  all_goals decide

#print axioms joint_01_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 40000000000000), 'maintenance_kg_s': Fraction(3, 4)}; binding resource: heat_w
def joint_02_binding : Row := ⟨413370291011397048549, 120000000000000000000, 34400000000000000⟩
def joint_02 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_02_binding, ⟨1500000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_02_maximum : IsMaximumRatio joint_02 293370291011397048549 34400000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_02_binding)
  · simp [joint_02]
  all_goals decide

#print axioms joint_02_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 40000000000000), 'maintenance_kg_s': Fraction(1, 1)}; binding resource: heat_w
def joint_03_binding : Row := ⟨413370291011397048549, 120000000000000000000, 34400000000000000⟩
def joint_03 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_03_binding, ⟨2000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_03_maximum : IsMaximumRatio joint_03 293370291011397048549 34400000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_03_binding)
  · simp [joint_03]
  all_goals decide

#print axioms joint_03_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 40000000000000), 'maintenance_kg_s': Fraction(3, 2)}; binding resource: heat_w
def joint_04_binding : Row := ⟨413370291011397048549, 120000000000000000000, 34400000000000000⟩
def joint_04 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_04_binding, ⟨3000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_04_maximum : IsMaximumRatio joint_04 293370291011397048549 34400000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_04_binding)
  · simp [joint_04]
  all_goals decide

#print axioms joint_04_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 40000000000000), 'maintenance_kg_s': Fraction(2, 1)}; binding resource: heat_w
def joint_05_binding : Row := ⟨413370291011397048549, 120000000000000000000, 34400000000000000⟩
def joint_05 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_05_binding, ⟨4000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_05_maximum : IsMaximumRatio joint_05 293370291011397048549 34400000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_05_binding)
  · simp [joint_05]
  all_goals decide

#print axioms joint_05_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 80000000000000), 'maintenance_kg_s': Fraction(1, 2)}; binding resource: maintenance_kg_s
def joint_06_binding : Row := ⟨1000000, 100000, 93⟩
def joint_06 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨1240110873034191145647, 240000000000000000000, 68800000000000000⟩, joint_06_binding, ⟨1200000, 5000, 11⟩]
theorem joint_06_maximum : IsMaximumRatio joint_06 300000 31 := by
  apply maximum_ratio_of_tight_row (r := joint_06_binding)
  · simp [joint_06]
  all_goals decide

#print axioms joint_06_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 80000000000000), 'maintenance_kg_s': Fraction(3, 4)}; binding resource: heat_w
def joint_07_binding : Row := ⟨1240110873034191145647, 240000000000000000000, 68800000000000000⟩
def joint_07 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_07_binding, ⟨1500000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_07_maximum : IsMaximumRatio joint_07 1000110873034191145647 68800000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_07_binding)
  · simp [joint_07]
  all_goals decide

#print axioms joint_07_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 80000000000000), 'maintenance_kg_s': Fraction(1, 1)}; binding resource: heat_w
def joint_08_binding : Row := ⟨1240110873034191145647, 240000000000000000000, 68800000000000000⟩
def joint_08 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_08_binding, ⟨2000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_08_maximum : IsMaximumRatio joint_08 1000110873034191145647 68800000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_08_binding)
  · simp [joint_08]
  all_goals decide

#print axioms joint_08_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 80000000000000), 'maintenance_kg_s': Fraction(3, 2)}; binding resource: heat_w
def joint_09_binding : Row := ⟨1240110873034191145647, 240000000000000000000, 68800000000000000⟩
def joint_09 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_09_binding, ⟨3000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_09_maximum : IsMaximumRatio joint_09 1000110873034191145647 68800000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_09_binding)
  · simp [joint_09]
  all_goals decide

#print axioms joint_09_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 80000000000000), 'maintenance_kg_s': Fraction(2, 1)}; binding resource: heat_w
def joint_10_binding : Row := ⟨1240110873034191145647, 240000000000000000000, 68800000000000000⟩
def joint_10 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_10_binding, ⟨4000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_10_maximum : IsMaximumRatio joint_10 1000110873034191145647 68800000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_10_binding)
  · simp [joint_10]
  all_goals decide

#print axioms joint_10_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 20000000000000), 'maintenance_kg_s': Fraction(1, 2)}; binding resource: maintenance_kg_s
def joint_11_binding : Row := ⟨1000000, 100000, 93⟩
def joint_11 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, joint_11_binding, ⟨1200000, 5000, 11⟩]
theorem joint_11_maximum : IsMaximumRatio joint_11 300000 31 := by
  apply maximum_ratio_of_tight_row (r := joint_11_binding)
  · simp [joint_11]
  all_goals decide

#print axioms joint_11_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 20000000000000), 'maintenance_kg_s': Fraction(3, 4)}; binding resource: maintenance_kg_s
def joint_12_binding : Row := ⟨1500000, 100000, 93⟩
def joint_12 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, joint_12_binding, ⟨1200000, 5000, 11⟩]
theorem joint_12_maximum : IsMaximumRatio joint_12 1400000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_12_binding)
  · simp [joint_12]
  all_goals decide

#print axioms joint_12_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 20000000000000), 'maintenance_kg_s': Fraction(1, 1)}; binding resource: maintenance_kg_s
def joint_13_binding : Row := ⟨2000000, 100000, 93⟩
def joint_13 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩, joint_13_binding, ⟨1200000, 5000, 11⟩]
theorem joint_13_maximum : IsMaximumRatio joint_13 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_13_binding)
  · simp [joint_13]
  all_goals decide

#print axioms joint_13_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 20000000000000), 'maintenance_kg_s': Fraction(3, 2)}; binding resource: heat_w
def joint_14_binding : Row := ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩
def joint_14 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_14_binding, ⟨3000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_14_maximum : IsMaximumRatio joint_14 353370291011397048549 17200000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_14_binding)
  · simp [joint_14]
  all_goals decide

#print axioms joint_14_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 20000000000000), 'maintenance_kg_s': Fraction(2, 1)}; binding resource: heat_w
def joint_15_binding : Row := ⟨413370291011397048549, 60000000000000000000, 17200000000000000⟩
def joint_15 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_15_binding, ⟨4000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_15_maximum : IsMaximumRatio joint_15 353370291011397048549 17200000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_15_binding)
  · simp [joint_15]
  all_goals decide

#print axioms joint_15_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 40000000000000), 'maintenance_kg_s': Fraction(1, 2)}; binding resource: maintenance_kg_s
def joint_16_binding : Row := ⟨1000000, 100000, 93⟩
def joint_16 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨1240110873034191145647, 120000000000000000000, 34400000000000000⟩, joint_16_binding, ⟨1200000, 5000, 11⟩]
theorem joint_16_maximum : IsMaximumRatio joint_16 300000 31 := by
  apply maximum_ratio_of_tight_row (r := joint_16_binding)
  · simp [joint_16]
  all_goals decide

#print axioms joint_16_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 40000000000000), 'maintenance_kg_s': Fraction(3, 4)}; binding resource: maintenance_kg_s
def joint_17_binding : Row := ⟨1500000, 100000, 93⟩
def joint_17 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨1240110873034191145647, 120000000000000000000, 34400000000000000⟩, joint_17_binding, ⟨1200000, 5000, 11⟩]
theorem joint_17_maximum : IsMaximumRatio joint_17 1400000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_17_binding)
  · simp [joint_17]
  all_goals decide

#print axioms joint_17_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 40000000000000), 'maintenance_kg_s': Fraction(1, 1)}; binding resource: maintenance_kg_s
def joint_18_binding : Row := ⟨2000000, 100000, 93⟩
def joint_18 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨1240110873034191145647, 120000000000000000000, 34400000000000000⟩, joint_18_binding, ⟨1200000, 5000, 11⟩]
theorem joint_18_maximum : IsMaximumRatio joint_18 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_18_binding)
  · simp [joint_18]
  all_goals decide

#print axioms joint_18_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 40000000000000), 'maintenance_kg_s': Fraction(3, 2)}; binding resource: maintenance_kg_s
def joint_19_binding : Row := ⟨3000000, 100000, 93⟩
def joint_19 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨1240110873034191145647, 120000000000000000000, 34400000000000000⟩, joint_19_binding, ⟨1200000, 5000, 11⟩]
theorem joint_19_maximum : IsMaximumRatio joint_19 2900000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_19_binding)
  · simp [joint_19]
  all_goals decide

#print axioms joint_19_maximum

-- budget perturbation: {'heat_w': Fraction(1240110873034191145647, 40000000000000), 'maintenance_kg_s': Fraction(2, 1)}; binding resource: heat_w
def joint_20_binding : Row := ⟨1240110873034191145647, 120000000000000000000, 34400000000000000⟩
def joint_20 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, joint_20_binding, ⟨4000000, 100000, 93⟩, ⟨1200000, 5000, 11⟩]
theorem joint_20_maximum : IsMaximumRatio joint_20 1120110873034191145647 34400000000000000 := by
  apply maximum_ratio_of_tight_row (r := joint_20_binding)
  · simp [joint_20]
  all_goals decide

#print axioms joint_20_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 10000000000000), 'maintenance_kg_s': Fraction(1, 2)}; binding resource: maintenance_kg_s
def joint_21_binding : Row := ⟨1000000, 100000, 93⟩
def joint_21 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 30000000000000000000, 8600000000000000⟩, joint_21_binding, ⟨1200000, 5000, 11⟩]
theorem joint_21_maximum : IsMaximumRatio joint_21 300000 31 := by
  apply maximum_ratio_of_tight_row (r := joint_21_binding)
  · simp [joint_21]
  all_goals decide

#print axioms joint_21_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 10000000000000), 'maintenance_kg_s': Fraction(3, 4)}; binding resource: maintenance_kg_s
def joint_22_binding : Row := ⟨1500000, 100000, 93⟩
def joint_22 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 30000000000000000000, 8600000000000000⟩, joint_22_binding, ⟨1200000, 5000, 11⟩]
theorem joint_22_maximum : IsMaximumRatio joint_22 1400000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_22_binding)
  · simp [joint_22]
  all_goals decide

#print axioms joint_22_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 10000000000000), 'maintenance_kg_s': Fraction(1, 1)}; binding resource: maintenance_kg_s
def joint_23_binding : Row := ⟨2000000, 100000, 93⟩
def joint_23 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 30000000000000000000, 8600000000000000⟩, joint_23_binding, ⟨1200000, 5000, 11⟩]
theorem joint_23_maximum : IsMaximumRatio joint_23 1900000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_23_binding)
  · simp [joint_23]
  all_goals decide

#print axioms joint_23_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 10000000000000), 'maintenance_kg_s': Fraction(3, 2)}; binding resource: maintenance_kg_s
def joint_24_binding : Row := ⟨3000000, 100000, 93⟩
def joint_24 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 30000000000000000000, 8600000000000000⟩, joint_24_binding, ⟨1200000, 5000, 11⟩]
theorem joint_24_maximum : IsMaximumRatio joint_24 2900000 93 := by
  apply maximum_ratio_of_tight_row (r := joint_24_binding)
  · simp [joint_24]
  all_goals decide

#print axioms joint_24_maximum

-- budget perturbation: {'heat_w': Fraction(413370291011397048549, 10000000000000), 'maintenance_kg_s': Fraction(2, 1)}; binding resource: maintenance_kg_s
def joint_25_binding : Row := ⟨4000000, 100000, 93⟩
def joint_25 : List Row := [⟨240000000, 3000000, 860⟩, ⟨40000000, 1200000, 549⟩, ⟨100000000000000000, 8000000000000000, 815060000000⟩, ⟨200000000000000000000, 600000000000000000, 1550000600000000⟩, ⟨413370291011397048549, 30000000000000000000, 8600000000000000⟩, joint_25_binding, ⟨1200000, 5000, 11⟩]
theorem joint_25_maximum : IsMaximumRatio joint_25 1300000 31 := by
  apply maximum_ratio_of_tight_row (r := joint_25_binding)
  · simp [joint_25]
  all_goals decide

#print axioms joint_25_maximum

end Noos
