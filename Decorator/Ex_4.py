def log(func):
    def wrapper(*args, **kwargs):
        print("Calling Function ",func.__name__)
        func(*args, **kwargs)
    return wrapper

def timer(func):
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print("Execution time:",end_time - start_time)
        print("Result:", result)
        return result
    return wrapper

@log
@timer
def hello(num1, num2):
    return num1 + num2

hello(5, 10)