import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import pearsonr

#jika belum terinstal, ketik di terminal: pip install packaging

#----------------------------------
# 1. Data
#==================================

X = np.array([1, 2, 3, 4, 5]) # Jam Belajar
Y = np.array([60, 65, 70, 80, 90]) # Nilai


#----------------------------------
# 2. Hitung Pearson
#==================================

r, p = pearsonr(X, Y)

print("=== HASIL PEARSON ===")

print(f"Pearson Korelasi (r): {r:.3f}")
print(f"P-value:   {p:.5f}")

#----------------------------------
# 3. Scarter Plot
#==================================

plt.figure(figsize=(6, 4))
plt.scatter(X, Y)


#----------------------------------
# 4. Garis Regresi
#==================================

m, b = np.polyfit(X, Y, 1)
plt.plot(X, m*X + b, color='red')


#----------------------------------
# . Label dan Judul
#==================================

plt.title(f"Scatter Plot jam belajar vs nilai\nr={r:.3f}")
plt.xlabel("Jam Belajar")
plt.ylabel("Nilai")

plt.grid()
plt.show()