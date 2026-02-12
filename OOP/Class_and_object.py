class Car:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    
    def start(self):
        print(self.name,"is Starting")

car_1 = Car("BMW", "Red")
# print(car_1.name)
# car_2 = Car("Porsche", "Black")

car_1.start()