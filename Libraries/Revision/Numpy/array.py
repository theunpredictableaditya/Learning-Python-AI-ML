import numpy as np

array = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8]])

# #first column selection
# print(array[:, 0])
# #second column selection
# print(array[:, 3])

# #selection every row but column by skipping one 
# print("selection every row but column by skipping one")
# print(array[:, 0::2])
# print("Having every row but elements of that row are reversed")
# print(array[:, ::-1])



## Vectorized Math Functions
# print(np.sqrt(array))

# radii = np.array([5, 6, 7])

# Area = np.pi * radii**2
# print(Area)



## Element wise Arithemetic

# array1 = np.array([1, 2, 3])
# array2 = np.array([5, 7, 9])

# array3 = array1 + array2

# print(array3)




# Comparison Operator
score = np.array([50, 40, 20, 80, 25, 60, 29, 45])

print(score < 40)

score[score < 40] = 0
print(score)