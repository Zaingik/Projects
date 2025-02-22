class Employee:
   
    language="Python"
    salary=1200000

# Self always given to methods

    @staticmethod # Not use of self
    def greet():
        print("Good Morning")

    def getInfo(self): # self the object on which it run...
        print(f"The language is {self.language}. The salary is {self.salary}")

harry=Employee()
print(harry.salary , harry.language)
# harry.getInfo() # It convert to below:
Employee.getInfo(harry)
Employee.greet() # No argument is passed