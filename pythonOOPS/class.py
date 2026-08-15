# class Rectangle:
#     length = 0
#     width = 0

# r1 = Rectangle()

# print(r1.length)
# print(r1.width)

## W3 Code Challenge

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name}")

p1 = Person("John", 36)
p1.greet()