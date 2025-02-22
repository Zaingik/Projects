class Employee:
    a=1
class Programmer(Employee):
    b=2
class Manager(Programmer):
    c=3
e = Employee()
print(e.a)
# print(e.b) # Give error
o = Manager()
print(o.a , o.b , o.c)