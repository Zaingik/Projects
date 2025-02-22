class calculator:

    def __init__(self,no):
        self.no=no

    def square(self):
        print(f"The square of a number is = {self.no **2} ")

    def cube(self):
        print(f"The cube of a number is = {self.no **3} ")

    def squareroot(self):
        print(f"The square root of a number is = {self.no **(1/2)} ")
    
    @staticmethod
    def greet():
        print("Hello there")
    
no=int(input("Enter a number = "))
value=calculator(no)
calculator.square(value)
calculator.cube(value)
calculator.squareroot(value)
calculator.greet()