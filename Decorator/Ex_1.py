def welcome(func):
    def wrapper():
        print("Welcome..!")
        func()
        print("Thanks for using!")
    return wrapper

@welcome
def guest():
    return

guest()