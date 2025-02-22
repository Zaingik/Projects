class Employee:
   
    language="Python"
    salary=1200000

    def __init__(self,name,language,salary): # Dunder method which is automatically called as object is created
        print("I am creating an object") # By self.name it is set to instance attribute
        self.name=name
        self.language=language
        self.salary=salary
    @staticmethod # Not use of self
    def greet():
        print("Good Morning")

    def getInfo(self): # self the object on which it run...
        print(f"The language is {self.language}. The salary is {self.salary}")

 
harry=Employee("Jutt" , "Java" , 1300000)
harry.name="Zain"
print(harry.name , harry.salary , harry.language)
Employee.greet()
Employee.getInfo(harry)
# rohan=Employee() # Dunder method automatically called
