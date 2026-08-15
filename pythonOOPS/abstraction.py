from abc import ABC, abstractmethod

class enforce(ABC):
    @abstractmethod
    def enginestart():
        pass

class Car(enforce):
    def enginestart(self):
        print("engine started")

c1 = Car()
c1.enginestart()