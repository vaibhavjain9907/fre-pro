import numpy as np
import matplotlib.pyplot as plt

arr_2d = np.random.binomial(n=1, p=0.5, size=(100, 6))

heads_per_column = arr_2d.sum(axis=0)

plt.bar(range(1, 7), heads_per_column)
plt.xlabel('Toss Number')
plt.ylabel('Number of Heads')
plt.title('Number of Heads per Toss Position (100 Trials)')
plt.show()