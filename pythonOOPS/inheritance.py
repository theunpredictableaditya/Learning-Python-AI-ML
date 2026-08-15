# class Animal():
#     def __init__(self, name):
#         self.name = name

#     def printDetails(self):
#         print(f"Hello Your name is {self.name}")

# class Human(Animal):
#     pass

# obj = Animal("Lion")

# obj2 = Human("John")

# obj2.printDetails()

class BagFactory():
    def __init__(self, material, zip, pockets):
        self.material = material
        self.zip = zip
        self.pockets = pockets

    def details(self):
        print(self.material, self.zip, self.pockets)

class Reebok(BagFactory):
    def __init__(self, material, zip, pockets, color):
        super().__init__(material, zip, pockets)
        self.color = color

    def details(self):
        print(self.color)
        return super().details()

obj = Reebok("Cotton", 5, 4, "Bergundy")
obj.details()
