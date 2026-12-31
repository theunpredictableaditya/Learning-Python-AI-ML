import numpy as np

# Process Of virtually expanding dimensions of an smaller array 
# to match the size of larger array to perform any operations 
# is called as broadcasting

# One of the dimensions should be matched in both array 
#OR
# THere should be one dimension of 1

array1 = np.array([[1, 2, 3, 4]])
array2 = np.array([[1], [2], [3], [4]])

print(array1.shape)
print(array2.shape)

print(array1 * array2)


array3 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
array4 = np.array([[11],[12],[13],[14],[15],[16],[17],[18],[19],[20]])

print(array3 * array4)
print((array3 * array4).shape)