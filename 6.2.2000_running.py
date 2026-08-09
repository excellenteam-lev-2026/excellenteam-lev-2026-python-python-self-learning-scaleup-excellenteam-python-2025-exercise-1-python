import time

def timer(f, *args, **kwargs):
    start = time.time()
    f(*args, **kwargs)
    end = time.time()
    return end - start

if __name__ == "__main__":
    print(timer(print, "Hello"))
    print(timer(zip, [1, 2, 3], [4, 5, 6]))
    print(timer("Hi {name}".format, name="Bug"))
