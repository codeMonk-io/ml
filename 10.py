
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

iris = load_iris()

X = iris.data
y = iris.target

# Reduce to 2 dimensions
pca = PCA(n_components=2)

X_pca = pca.fit_transform(X)

plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=y
)

plt.xlabel("PCA 1")
plt.ylabel("PCA 2")
plt.title("PCA on Iris Dataset")

plt.show()


