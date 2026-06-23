# Without Abstraction
marks=[20,30,40,50,60]
total=sum(marks)
average=sum(marks)/len(marks)
if average>=90:
    print("A")
elif average>=75:
    print("B")
else:
    print("C")


class student:
    def calculate_grade(self,marks):
        total=sum(marks)
        average=sum(marks)/len(marks)
        if average>=90:
            print("A")
        elif average>=75:
            print("B")
        else:
            print("C")
s=student()
s.calculate_grade([20,39,89,56,82])

#With Abstraction
from abc import ABC,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class card(payment):
    def pay(self):
            print("Card payment successfull")
class upi(payment):
    def pay(self):
        print("upi payment successfull")
card().pay()