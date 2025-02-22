class Employee:
    a=1
    
    @ classmethod
    def show(cls):
        print(f"The attribute is {cls.a}")

e=Employee()

e.a = 45 # It will run instance attribute

e.show()