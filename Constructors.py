# Constructors are special methods in Python classes that are automatically 
# called when an object is created.
# The most common constructor in Python is the __init__ method.

class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
p1 = person("attar", 25)
print(p1.name)
print(p1.age)
print(p1.introduce())  # Output: Hello, my name is attar and I am 25 years old.
