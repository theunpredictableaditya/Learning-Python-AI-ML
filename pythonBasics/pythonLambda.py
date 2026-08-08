# x = lambda a , b : a+b

# print(x(5, 10))

def multiplyUnknown(n):
    return lambda a: a * n

number = (multiplyUnknown(11))
print(number(2))