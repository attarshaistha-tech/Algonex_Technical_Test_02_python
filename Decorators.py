#  Decorators in python

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()
        print("Time taken:", end - start, "seconds")

        return result

    return wrapper


@timer
def process_data():
    for i in range(1000000):
        pass


process_data()