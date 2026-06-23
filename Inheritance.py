# Inheritance lin python that eliminates duplicate code and allows to use code from parent class to child class

# Inheritance in Python

class Person:
    def __init__(self, name, attendance):
        self.name = name
        self.attendance = attendance

    def display(self):
        print(self.name)

    def login(self):
        print(f"Login successful {self.name}, having attendance {self.attendance}")

class Student(Person):
    pass

s = Student("Attar", 19)
s.login()

#Add funnctionality using super() without changing main class parameters

class user:
    def __init__(self,name,email):
        self.name=name
        self.email=email
        print(f"name is {self.name} and email is {self.name}")
class student(user):
    def __init__(self,name,email,cgpa):
        super().__init__(name,email)
        self.cgpa=cgpa
        print(f"name is {self.name} and email is {self.name}",cgpa is {self.cgpa})        
s1=student("attar","attar@gmail.com",90)