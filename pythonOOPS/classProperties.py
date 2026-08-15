# Modify Properties
class Car:
    pass

c1 = Car()
c1.name = "BMW"
print(c1.name)

# deleting Properties
del c1.name
# print(c1.name) # cannot be done

# class properties (Static Data Members )vs object properties
class Person():
    species = "Human"   # Available to all objects

    def __init__(self, name):
        self.name = name    # Each Object Have Different Value For Their Properties