# Method Overloading(same methods but different parameters)
class demo:
    def add(self,a,b):
        print(a+b)
    def add(self,a,b,c):
        print(a+b+c)
d=demo()
d.add(20,30,89)

#Alternate methods for overloading
#1 use default arguments
class calculator:
    def add(self,a,b,c=0):
        print(a+b+c)
obj=calculator()
obj.add(10,20)
obj.add(10,20,30)

#2. using *args
class calculator:
    def add(self,*numbers):
        print(sum(numbers))
obj=calculator()
obj.add(10,20)
obj.add(10,20,30)


# Method Overridiing(same methods but different behavior in child class)
class user:
    def dashboard(self):
        print("user dashboad")
class student(user):
    def dashboard(self):
        print("student userboard")
class trainer(user):
    def dashboard(self):
        print("trainer dashboard")
s1=student()
s1.dashboard()
s1=user()
s1.dashboard()
s1=trainer()
s1.dashboard()


