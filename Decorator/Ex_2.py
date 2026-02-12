def double(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(result * 2)
    return wrapper

@double
def get_number(num):
    return num

get_number(6)