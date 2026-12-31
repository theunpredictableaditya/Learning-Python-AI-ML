import numpy as np

ages = np.array([[10, 20, 15, 17, 25, 45, 18, 19], 
                 [16, 41, 20, 22, 21, 65, 12, 10]])

teenagers = ages[ages < 18]
# adults = ages[(ages >=18) & (ages < 40)]
evens = ages[ages % 2 == 0]
print(evens)
# print(adults)
print(teenagers)


# TO preserve the dimensions
# we use np.where were the parameters are condition, array, fill value

adults = np.where(ages >=18, ages, 0)
print(adults)
adults = np.where(ages >=18, ages, -1)
print(adults)