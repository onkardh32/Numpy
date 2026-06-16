import numpy as np

# Accessing/changing specific elements, rows, columns, etc.
a = np.array([[1, 2, 3, 4, 5, 6, 7],
              [8, 9, 2, 3, 4, 5, 6]])

print(a)
print(a.shape)      # (2, 7)

# Get a specific element (row 1, column 5)
print(a[1, 5])      # 5

# Get a specific row (row 0, all columns)
print(a[0, :])      # [1 2 3 4 5 6 7]

# Get a specific column (all rows, column index 2)
print(a[:, 2])      # [3 2]

# Getting little more fancy
# Slicing syntax: [start_index : end_index : step]
# Note: start_index is included, end_index is **excluded**

# Below tells that in 0th row go from 1st col to 5th col (index 6 is excluded) & PRINT EVERY 2nd
print(a[0, 1:6:2])  # [2 4 6]

# You can assign values to a column if you have the same number of elements
# Here a[:,2] has 2 elements (rows), and [1,2] also has 2 elements
a[:, 2] = [1, 2]

# Get every 2nd element from index 1 up to (but not including) the last element, in row 0
print(a[0, 1:-1:2])   # [2 4 6] (now column 2 has 1,2 instead of 3,2)

# Modify an element / slice
# Set all values in column index 2 to 5
a[:, 2] = 5

print(a)
# Output:
# [[1 2 5 4 5 6 7]
#  [8 9 5 3 4 5 6]]

# 3D array visualization: (blocks, rows, columns)
# Shape: (2, 2, 2) means: 2 blocks, each with 2 rows and 2 columns
# Block = first dimension (blue)
# Row = second dimension (yellow)  
# Column = third dimension (values inside)
c = np.array([[[1, 2], [3, 4]],   # Block 0 (blue) - 2x2 matrix
              [[5, 6], [7, 8]]])  # Block 1 (yellow) - 2x2 matrix

print(c)
print(f"\nShape: {c.shape}\n")

# Get a specific block (first block = block 0)
print(c[0])   # [[1 2]
              #  [3 4]]

# Get a specific element (block 1, row 0, column 1)
print(c[1, 0, 1])  # 6

# Get a specific row from a block (block 0, row 1)
print(c[0, 1])     # [3 4]

# Get a specific column from a block (block 1, column 0)
print(c[1, :, 0])  # [5 7]