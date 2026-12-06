import numpy as np

a = np.array([[1, 2],
              [3, 4]])

b = np.array([[5, 6],
              [7, 8]])

print("Element-wise:", a * b)

print("Matrix multiplication:", a @ b)

print("Dot product:", np.dot(a, b))