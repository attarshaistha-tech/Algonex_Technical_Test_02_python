#1 local variable
def my_function():
    local_var = 10
    print(local_var)

my_function()

#2 global variable
global_var=20
def my_func():
    print(global_var)
print(global_var)
my_func()

#Modifying global variables
y=90
def algonex():
    y=30
    return y
print(algonex())
algonex()
print(y)

y=90
def algonex():
    global y
    y=30
    return y
print(algonex())
algonex()
print(y)

#3 Enclosing(non-local)variables
def outer_function():
    enclosing_var="im dancing"
    def inner_function():
        print(enclosing_var)
    inner_function()
outer_function()

def outer_function():
    enclosing_var="original"
    def inner_function():
        nonlocal enclosing_var
        enclosing_var="modified"
        print(enclosing_var)
    inner_function()
    print(enclosing_var)
outer_function()

#4 Built-in variables
print(True)
print(False)
print(None)

t=10
print(t)

