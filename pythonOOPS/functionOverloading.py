def add(a, b, c = None):
    if c is not None:
        return a + b + c
    return a + b


print(add(1, 2))
print(add(1, 2, 3))