import numpy as np

# 2D arrays 
a = np.array([[1, 2, 3],
              [4, 5, 6]])

print(a[0], a[1])   # prints [1 2 3] [4 5 6]

# Get the number of dimensions
print(a.ndim)       # 2 (since it's a 2D array)

# Get shape (rows, columns)
print(a.shape)      # (2, 3) → 2 rows, 3 columns

# Get the data type
print(a.dtype)      # int64 (default on most systems)

# Specify data type explicitly if we need fewer bits
# e.g., uint8 uses only 8 bits → values 0–255
b = np.array([1, 2, 3], dtype='uint8')

# Get bytes allocated for one element (default int64 = 8 bytes)
print(a.itemsize)   # 8

# Total number of elements
print(a.size)       # 6

# Total bytes used by the array (64 bits = 8 bytes; 8 * 6 = 48 bytes)
print(a.nbytes)     # 48

# For b (uint8): 8 bits = 1 byte, so 3 elements → 3 bytes
print(b.nbytes)     # 3

