
import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(100, 4)  

x = data[:, 0]   
y = data[:, 1]  

plt.scatter(x, y)

plt.xlabel("Feature1")
plt.ylabel("Feature2")
plt.title("Scatter Plot (Feature1 vs Feature2)")

plt.show()