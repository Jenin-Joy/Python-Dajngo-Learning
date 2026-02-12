class Vehicle:
    def move(self):
        print("Car is moving")

class Car(Vehicle):
    pass

c = Car()
c.move()