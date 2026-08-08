# def countdown(n):
#     if n == 0:
#         print(n)
#         print("Done...")
#     else:
#         print(n)
#         countdown(n-1)

# countdown(5)


# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n-1)

# print(factorial(5))


# In Depth Limits Of Recursion 
import sys
print(sys.getrecursionlimit())

# sys.setrecursionlimit(x) # This might cause crashes 