import pywt 
import numpy as np
import matplotlib.pyplot as plt

#jika belum terinstal, ketik di terminal : pip install PyWavelets

# Data Sinyal
data= np.array([5, 7, 3, 1, 8, 6, 4, 2])

# Dekomposisi dengan Wavelet haar
CA, CD = pywt.dwt(data, 'haar')

# Plot
plt.figure(figsize=(8, 6))

plt.subplot(3, 1, 1)
plt.plot(data, marker='o')  
plt.title('Data Asli')

plt.subplot(3, 1, 2)
plt.plot(CA, marker='o', color='orange')
plt.title('Approximation Coefficients (CA)')    

plt.subplot(3, 1, 3)
plt.plot(CD, marker='o', color='green') 
plt.title('Detail Coefficients (CD)')

plt.tight_layout()
plt.show()