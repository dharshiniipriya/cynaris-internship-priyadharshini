import numpy as np

hours = np.array([1, 2, 3, 4, 5])
marks = np.array([20, 40, 60, 80, 100])

print("Mean:", np.mean(marks))

print("Standard Deviation:", np.std(marks))

print("Correlation:", np.corrcoef(hours, marks))