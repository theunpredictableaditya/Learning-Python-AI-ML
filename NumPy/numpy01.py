import numpy as np

# arr = np.array([1, 2, 3, 4, 5])

# print(arr)

# print(type(arr))

## check version of numpy
# print(np.__version__)


## Multi dimensional array
# mda = np.array([[[1, 2, 3], [4, 5, 6]]])

# print(mda)
# ## check dimesion of array
# print(mda.ndim)

# ## Accessing elements
# # First element of 1st dimesion
# print(mda[0, 0, 0])


# ## Numpy array slicing
# arr = np.array([1, 2, 3, 4, 5])
# # print(arr[0:1:2])
# # datatype of an array
# # print(arr.dtype)
# # change datatype of an array
# newArr = arr.astype(bool)
# # print(newArr)

# ## Numpy copy and view
# # a = arr.copy()
# # a[0] = 31
# # print(a)
# # print(arr)

# b = arr.view()
# b[0] = 31
# print(b)
# print(arr)



# ## Shape or an array
# arr = np.array([[[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]]])
# # print(arr.shape)

# # Iterating in dimesional array
# # for x in np.nditer(arr):
# #     print(x)

# for idx, x in np.ndenumerate(arr):
#     print(f"Index: {idx}:- ", x)
#     print(type(idx))


# arr1 = np.array([1, 2, 3])
# arr2 = np.array([4, 5, 6])
# arr = np.concatenate((arr1, arr2),axis=1)
# print(arr)

# arr = np.stack((arr1, arr2), axis=1)
# print(arr)

# arr = np.dstack((arr1, arr2))
# arr = np.vstack((arr1, arr2))
# print(arr)


# arr3 = np.array([[1, 2], [3, 4]])
# arr4 = np.array([[5, 6], [7, 8]])
# arr = np.concatenate((arr3, arr4), axis=1)
# print(arr)

# arr = np.stack((arr3, arr4), axis=0)
# print(arr)


arr1 = np.array([1, 2, 3, 4, 5, 6])
arr = np.array_split(arr1, 4)

arr2 = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])
# arr= np.array_split(arr2, 3)

arr3 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]])
arr = np.array_split(arr3, 3, axis=1)
arr = np.hsplit(arr3, 3)
print(arr)