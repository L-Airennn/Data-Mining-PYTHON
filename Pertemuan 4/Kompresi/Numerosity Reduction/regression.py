import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Data
X = np.array([1, 2, 3, 4, 5]).reshape(-1,1)
Y = np.array([60, 65, 70, 80, 90])

# Model regresi
model = LinearRegression()
model.fit(X, Y)

# Prediksi
Y_pred = model.predict(X)

print("Koefisien (slope):", model.coef_[0])
print("Intercept:", model. intercept_)

# Visualisasi
plt.scatter(X, Y)
plt.plot(X, Y_pred)

plt.xlabel("Jam Belajar")
plt.ylabel("Nilai")
plt.title("Linear Regression")
plt. show()