
from sklearn.datasets import load_iris
from sklearn.cluster import AgglomerativeClustering
import matplotlib.pyplot as plt

iris = load_iris()
X = iris.data[:, :2]
plt.figure(figsize=(10, 4))

single = AgglomerativeClustering(
    n_clusters=3,
    linkage='single'
)
labels_single = single.fit_predict(X)

plt.subplot(1, 2, 1)
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels_single
)
plt.title("Single Linkage")

complete = AgglomerativeClustering(
    n_clusters=3,
    linkage='complete'
)
labels_complete = complete.fit_predict(X)

plt.subplot(1, 2, 2)
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels_complete
)
plt.title("Complete Linkage")

plt.show()
