import GroupSequencing.Certificates.Table7

namespace GroupSequencing.Small

set_option maxRecDepth 20000

set_option Elab.async false

theorem part7_00_check : part7_00.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_01_check : part7_01.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_02_check : part7_02.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_03_check : part7_03.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_04_check : part7_04.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_05_check : part7_05.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_06_check : part7_06.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_07_check : part7_07.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_08_check : part7_08.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_09_check : part7_09.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_10_check : part7_10.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_11_check : part7_11.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_12_check : part7_12.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_13_check : part7_13.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_14_check : part7_14.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_15_check : part7_15.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_16_check : part7_16.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_17_check : part7_17.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_18_check : part7_18.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_19_check : part7_19.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_20_check : part7_20.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_21_check : part7_21.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_22_check : part7_22.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_23_check : part7_23.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_24_check : part7_24.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_25_check : part7_25.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_26_check : part7_26.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_27_check : part7_27.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_28_check : part7_28.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_29_check : part7_29.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_30_check : part7_30.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem part7_31_check : part7_31.all (Entry.check 7 table7) = true := by
  decide +kernel

theorem table7_check : table7.check 7 = true := by
  rw [Table.check, table7_all]
  simp only [part7_00_check, part7_01_check, part7_02_check, part7_03_check, part7_04_check, part7_05_check, part7_06_check, part7_07_check, part7_08_check, part7_09_check, part7_10_check, part7_11_check, part7_12_check, part7_13_check, part7_14_check, part7_15_check, part7_16_check, part7_17_check, part7_18_check, part7_19_check, part7_20_check, part7_21_check, part7_22_check, part7_23_check, part7_24_check, part7_25_check, part7_26_check, part7_27_check, part7_28_check, part7_29_check, part7_30_check, part7_31_check, Bool.true_and, Bool.and_true]
  decide +kernel

end GroupSequencing.Small
