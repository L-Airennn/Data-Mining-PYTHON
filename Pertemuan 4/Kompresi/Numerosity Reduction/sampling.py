import pandas as pd 
import numpy as np


# Membuat Data Dummy

np.random.seed(0)
data = pd.DataFrame({
    "Nilai" : np.random.randint(50, 100, 100)
})

print("Jumlah Data Awal:", len(data))

# Sampling 10 data secara acak 
sampled_data = data.sample(n=10, random_state=1)    

print("\nHasil Sampling:")
print(sampled_data)

print("\nJumlah Data Setelah Sampling:", len(sampled_data))