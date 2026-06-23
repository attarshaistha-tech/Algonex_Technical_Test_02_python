# Arbitary Arguments
def total_salary(*args):
    print(args)
    print(*args)
    print(len(args))
    print(sum(args))
    print(type(args))
    print(min(args))
total_salary(50000,60000,55000)

# keyword arbitary arguments
def employee_details(**kwargs):
    print(kwargs)
    print(type(kwargs))
    print(kwargs["name"])
    print(kwargs.values())
    print(kwargs.keys())
employee_details(name="attar", age=25, department="IT")

#Recursive functions
def factorial(n):
    if n==0:
        return
    print(n)
    factorial(n-1)
factorial(5)

def factorial(n):
    if n==10:
        return
    print(n)
    factorial(n+1)
factorial(0)