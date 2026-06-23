# Generators 
def countdown(n):
    while n>0:
        yield n
    for i in countdown(n):
        print(i)

squares=[x*x for x in range(5)]

def demo():
    print("a")
    yield"attar"
    print("b")
    yield 2
g=demo()
print(g)
print(next(g))

def numbers():
    print("hey attar")
    print("hello spark")
    yield 1
    print("hello summer interns")
    yield 2
    yield 3
    k=numbers()
    print(next(k))

def numbers():
    yield 1
    yield 2
    yield 3
    k=numbers()
    next(k)
    for i in numbers():
        print(numbers)

