import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Data sederhana (jam belajar vs nilai)
X = np.array([
[1, 60], [2, 65], [3, 70], [4, 75],
[5, 80], [6, 85], [7, 90], [8, 95]

])

# Clustering menjadi 2 kelompok
kmeans = KMeans(n_clusters=2, random_state=0)
labels = kmeans. fit_predict(X)

print("Cluster setiap data:")
print(labels)

# Visualisasi
plt.scatter(X[:,0], X[:,1], c=labels)
plt.scatter(kmeans.cluster_centers_[:,0],
kmeans.cluster_centers_[:,1],
marker='X', s=200)

plt.xlabel("Jam Belajar")
plt.ylabel("Nilai")
plt.title("Clustering K-Means")
plt.show()