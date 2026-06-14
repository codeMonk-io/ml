import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

data = np.random.randn(100, 4)   # 100 samples, 4 features

x = data[:, 0]    
y = data[:, 1]    
z = data[:, 2]    

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_trisurf(x, y, z, cmap='viridis')

ax.set_xlabel("Feature 1")
ax.set_ylabel("Feature 2")
ax.set_zlabel("Feature 3")
ax.set_title("3D Surface Plot")

# Display plot
plt.show()