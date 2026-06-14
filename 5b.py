import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(100, 4)   # 100 samples, 4 features

# Create box plot
plt.boxplot(data)

# Labels for each feature
plt.xticks([1, 2, 3, 4], ['Feature 1', 'Feature 2', 'Feature 3', 'Feature 4'])

plt.title("Box Plot of N-Dimensional Data")
plt.xlabel("Features")
plt.ylabel("Values")

plt.show()
