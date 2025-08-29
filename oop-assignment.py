# Base class
class Smartphone:
    def call(self):
        print("Samsung A52 is calling 0722123456")

    def browse(self):
        print("Samsung A52 is browsing example.com")


# Subclass with polymorphism
class SmartphonePro(Smartphone):
    def browse(self):
        print("iPhone 14 Pro is browsing example.com super fast!")


# Objects
phone1 = Smartphone()
phone2 = SmartphonePro()

# Using methods
phone1.call()
phone1.browse()

phone2.call()
phone2.browse()
# Base class
class Vehicle:
    def move(self):
        print("Vehicle is moving")


# Subclass: Car
class Car(Vehicle):
    def move(self):
        print("Car is driving")


# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print("Plane is flying")


# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        print("Boat is sailing")


# Objects
v1 = Car()
v2 = Plane()
v3 = Boat()

# Use move method
v1.move()
v2.move()
v3.move()