import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency

#jika belum terinstal, ketik di terminal: pip install python-dateutil


#----------------------------------
# 1. Input Data
#==================================

data = pd.DataFrame({
    "Lulus" : [10, 40],
    "Tidak Lulus" : [20, 30]
}, index=["Rendah", "Tinggi"])

print (" === TABEL OBSERVASI ===")
print (data)


#----------------------------------
# 2. Ujji Chi-Square 
#==================================

chi2, p, dof, expected = chi2_contingency(data, correction=False)

print("\n=== HASIL UJI CHI-SQUARE ===")

print(f"Chi-Square : {chi2:.4f}")
print(f"P-value : {p:.4f}")
print((f" df : {dof}"))



#----------------------------------
# 3. Frequensi Harapan
#==================================

expected_df = pd.DataFrame(expected, 
                           index=data.index, 
                           columns=data.columns)

print("\n=== FREKUENSI HARAPAN ===")
print(expected_df)


#----------------------------------
# 4. Hitung Phi (Kekuatan Hubungan)
#==================================

n = data.values.sum()
phi = np.sqrt(chi2 / n)

print(f"\n=== UKURAN HUBUNGAN (PHI) ===")
print(f"Phi Coefficient : {phi:.4f}")

#----------------------------------
# 5. Kesimpulan
#==================================

alpha = 0.05

print("\n=== KESIMPULAN ===")

if p < alpha:
    print("Karena p-value < 0.05, maka H0 ditolak. ")
    print("Artinya, terdapat hubungan yang SIGNIFIKAN antara Jam Belajar dan Kelulusan.")
else:
    print("Karena p-value >= 0.05, maka H0 gagal ditolak. ")
    print("Artinya, tidak terdapat hubungan yang SIGNIFIKAN antara Jam Belajar dan Kelulusan.")


# Interpretasi kekuatan hubungan

if phi < 0.1:
    kekuatan = "Sangat Lemah"
elif phi < 0.3:
    kekuatan = "Lemah"
elif phi < 0.5:
    kekuatan = "Sedang"
else: 
    kekuatan = "Kuat"

print(f"Kekuatan Hubungan (Phi) tergolong : {kekuatan}")