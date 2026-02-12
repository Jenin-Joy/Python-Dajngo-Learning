class Laptop:
    pass
####################
class Pen:
    pass

my_pen = Pen()
####################

class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def call(self):
        print(self.brand, self.price)

m_1 = Mobile("Samsung", 15000)
m_2 = Mobile("Apple", 80000)

# m_1.call()
# m_2.call()
##################

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):
        print("Woof! My name is ",self.name)

d_1 = Dog("Buddy", "Golden Retriever")
# d_1.bark()
######################

class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def grade(self):
        if(self.mark >= 90):
            print("A Grade")
        elif (self.mark >= 75):
            print("B Grade")
        else:
            print("C Grade")

s_1 = Student("Alice", 52)
# s_1.grade()
########################

class Car:
    def __init__(self, name, model):
        self.name = name
        self.model = model

    def details(self):
        print("Car:", self.name,", Model:", self.model)

c_1= Car("BMW", "M5")
c_1.details()