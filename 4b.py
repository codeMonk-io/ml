import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


data = np.random.randn(100, 4)

df = pd.DataFrame(data,
                  columns=['Feature1', 'Feature2',
                           'Feature3', 'Feature4'])

sns.heatmap(df.corr(), annot=True)

plt.title('Correlation Heatmap')
plt.show()