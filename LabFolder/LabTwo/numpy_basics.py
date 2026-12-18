"""Lab 2 - NumPy: fast arrays for numerical computing."""
import numpy as np

# 1. Creating arrays
a = np.array([1, 2, 3, 4, 5, 6])
m = a.reshape(2, 3)                     # 2 rows x 3 cols
print("shape:", m.shape, "dtype:", m.dtype)
print(np.zeros((2, 2)), np.ones(3), np.arange(0, 10, 2), np.linspace(0, 1, 5), sep="\n")

# 2. Vectorised math (no loops!)
print("squared:", a ** 2)
print("mean/std:", a.mean(), a.std())

# 3. Indexing, slicing, boolean masks
print("first row:", m[0], "| last col:", m[:, -1])
print("even numbers:", a[a % 2 == 0])

# 4. Broadcasting
col = np.array([[10], [20]])
print("broadcast add:\n", m + col)

# 5. Aggregations along an axis
print("column sums:", m.sum(axis=0), "| row sums:", m.sum(axis=1))

# 6. Random numbers (reproducible)
rng = np.random.default_rng(42)
data = rng.normal(loc=50, scale=10, size=1000)
print("sample mean ~", round(data.mean(), 2))

# 7. Linear algebra
A = np.array([[2, 1], [1, 3]])
b = np.array([1, 2])
print("solve Ax=b:", np.linalg.solve(A, b))
print("A @ A:\n", A @ A)
