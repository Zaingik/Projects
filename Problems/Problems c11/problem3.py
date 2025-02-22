class Employee:
    salary=234
    increment=20

    @ property
    def salaryAfterincrement(self):
        salary = (self.salary + self.salary * (self.increment/100))
        return salary
    @ salaryAfterincrement.setter
    def salaryAfterincrement(self , salary):
        self.increment = ((salary / self.salary)-1)*100 # Here self.salary is old salary



e = Employee()

print(e.salaryAfterincrement)
# e.salaryAfterincrement = 280.9
print(e.increment)
    
