import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


#----------------------------------
# 1. Data
#==================================

data = pd.DataFrame({
    "Jam Belajar" : [2, 4, 6, 8],
    "Nilai Tugas" : [5, 9, 11, 15]
})

print ("=== DATA AWAL ===")
print (data)


#----------------------------------
# 2. Standarisasi Data
#=================================

scaler = StandardScaler()
data_scaled = scaler.fit_transform(data)

print("\n=== DATA SETELAH STANDARISASI ===")
print(data_scaled)


#----------------------------------
# 3. PCA
#==================================

pca = PCA(n_components=2)
principal_components = pca.fit_transform(data_scaled)

# Ubah ke Dataframe
pca_df = pd.DataFrame(
    principal_components,
    columns=["PC1", "PC2"]
)

print("\n=== HASIL PRINCIPAL COMPONENT ANALYSIS (PCA) ===")

print(pca_df)


#----------------------------------
# 4. Explained Variance Ratio
#==================================

print("\n=== EXPLAINED VARIANCE RATIO ===")
print(pca.explained_variance_ratio_)

print("\n--- COMPONENT LOADINGS ---")
print(pd.DataFrame(
    pca.components_,
    columns=data.columns,
    index=["PC1", "PC2"]
))

#----------------------------------
#5. Kesimpulan
#==================================

explained = pca.explained_variance_ratio_

print("\n=== KESIMPULAN ===")
print(f"PC1 menjelaskan {explained[0]*100:.2f}% variasi data.")
print(f"PC2 menjelaskan {explained[1]*100:.2f}% variasi data.")

if explained[0] > 0.8:
    print("Karena PC1 sudah menjelaskan sebagian besar variasi data, maka dimensi data dapat direduksi menjadi 1 komponen utama saja.")
else:   
    print("Karena PC1 belum menjelaskan sebagian besar variasi data, maka lebih dari 1 komponen utama masih diperlukan untuk merepresentasikan data dengan baik.")


#----------------------------------
# 6. Visualisasi PCA
#==================================

plt.figure(figsize=(6, 4))
plt.scatter(pca_df["PC1"], pca_df["PC2"], color='blue')

for i in range(len(pca_df)):
    plt.text(pca_df["PC1"][i], pca_df["PC2"][i], f"objek- {i+1}", fontsize=9)

plt.axhline(0, color='gray', linestyle='--')
plt.axvline(0, color='gray', linestyle='--')
plt.title("Visualisasi Hasil PCA")
plt.xlabel("Principal Component 1 (PC1)")
plt.ylabel("Principal Component 2 (PC2)")
plt.grid(True) 
plt.show()        