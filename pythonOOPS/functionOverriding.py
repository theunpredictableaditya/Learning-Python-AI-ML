class Animal():
    def speak(self):
        print("Animal Can Have Lots Of Sounds")

class Dog(Animal):
    def speak(self):
        print("Dog Barks!!")

d1 = Dog()
d1.speak()