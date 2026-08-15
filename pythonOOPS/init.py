class Person:
    def __init__(this, name, age):
        this.name = name
        this.age = age

    def greet(this):
        print(f"Hello! {this.name}, Your age is {this.age}")

p1 = Person("John Wick", 25)
p1.greet()