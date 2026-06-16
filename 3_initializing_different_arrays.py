import numpy as np

# All 0's matrix
# To get 5 elements all with 0's
# Pass the shape to zeros function
b = np.zeros(5)
print(b)  # [0. 0. 0. 0. 0.]

# For 2D array it would look like this
a = np.zeros((2, 3))
print(a)
# [[0. 0. 0.]
#  [0. 0. 0.]]

# To create a 3D array
c = np.zeros((2, 3, 4))
print(c)
# Creates 2 blocks, each with 3 rows and 4 columns, all zeros

# All 1's matrix
d = np.ones((4, 2, 2))
print(d)
# Creates 4 blocks, each with 2 rows and 2 columns, all ones

# You can also specify the data type if you want all int32
d = np.ones((4, 2, 2), dtype='int32')
print(d)
# Now all values are 1 as integers (not floats)

# To initialize with any other number
# This function takes 2 parameters: first is shape, second is value
d = np.full((2, 2), 90)
print(d)
# [[90 90]
#  [90 90]]

# u may add the data type too as did with 2d
d = np.full((2, 2), 90,dtype='uint8')

# to fill the existing array with newer values
# Pass that array then 2nd argumnt is value
np.full_like(a,4)

# Random decimal numbers
print(np.random.rand(4,2))

#Random integer value
# imp distinction here we do pass the value first then size instead 
# of shape the values are from 0 to 7 (7 is exclusive)
print(np.random.randint(7,size=(3,3)))

# can also pass the start to end
print(np.random.randint(1,7,size=(3,3)))
