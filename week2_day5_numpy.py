import numpy as np
import time

np.random.seed(42)

# 1D, 2D, 3D arrays
arr1d = np.array([10, 20, 30, 40, 50])
arr2d = np.random.randint(40, 100, size=(5, 4))
arr3d = np.random.randint(10, 50, size=(2, 3, 4))

print("1D:\n", arr1d)
print("\n2D:\n", arr2d)
print("\n3D shape:", arr3d.shape)
print(arr3d)
print("\nReshaped 1D:\n", arr1d.reshape(5, 1))

# Vectorised operations
print("\nAdd 5:", arr1d + 5)
print("Multiply by 2:", arr1d * 2)
print("Sum axis=0:", arr2d.sum(axis=0))
print("Sum axis=1:", arr2d.sum(axis=1))
print("Broadcasting:\n", arr2d + np.array([5, 10, 15, 20]))

# Boolean masking and fancy indexing
mask = arr1d > 30
print("\nMask > 30:", mask)
print("Values > 30:", arr1d[mask])
print("2D values >= 80:\n", arr2d[arr2d >= 80])
print("\nFancy indexing rows:\n", arr2d[[0, 2, 4]])
print("Fancy indexing pairs:\n", arr2d[[0, 1, 2], [0, 1, 2]])

# Statistics
print("\nMean:", arr1d.mean())
print("Std:", arr1d.std())
print("Percentiles:", np.percentile(arr1d, [25, 50, 75, 90]))
print("Correlation:", np.corrcoef(arr2d[:, 0], arr2d[:, 1])[0, 1])

# Performance comparison 1M rows
big = np.random.randn(1000000)

start = time.perf_counter()
numpy_result = np.sum(big * 2 + 1)
numpy_time = time.perf_counter() - start

start = time.perf_counter()
loop_result = 0.0
for val in big:
    loop_result += val * 2 + 1
loop_time = time.perf_counter() - start

print(f"\nNumPy time: {numpy_time:.4f} sec")
print(f"Python loop time: {loop_time:.4f} sec")
print(f"NumPy is {loop_time / numpy_time:.1f}x faster")