from sklearn.linear_model import LinearRegression

x = [[1], [2], [3], [4], [5]]
y = [2, 4, 6, 8, 10]

model = LinearRegression()

model.fit(x, y)

predicted_value = model.predict([[6]])

intercept = model.intercept_
slope = model.coef_[0]

print(f"Predicted value when x = 6: {predicted_value[0]:.2f}")
print(f"Intercept: {intercept:.2f}")
print(f"Slope: {slope:.2f}")
#......................
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

np.random.seed(0)
x = 2 * np.random.rand(100, 1)
y = 4 + 3 * x + np.random.randn(100, 1)

plt.scatter(x, y, color='blue', label='Data points')
plt.xlabel('X values')
plt.ylabel('Y values')
plt.title('Scatter plot of the data')

model = LinearRegression()
model.fit(x, y)

y_pred = model.predict(x)

plt.plot(x, y_pred, color='red', linewidth=2, label='Best-fit line')
plt.legend()
plt.show()

print(f"Intercept: {model.intercept_[0]:.2f}")
print(f"Slope: {model.coef_[0][0]:.2f}")
