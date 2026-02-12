def my_decorator(func):
    def wrapper():
        print("Before calling the orginal funtion")
        func()
        print("After calling the orginal function")
    return wrapper

@my_decorator
def say_hello():
    print("Hello...!!")

say_hello()