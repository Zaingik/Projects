class Employee:
    a=1
    @ classmethod
    def show(cls):
        print(f"The attribute is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}"
       
    
    @name.setter
    def name(self , value): # Instance attribute that we made from existing instance attribute
        self.fname = value.split(" ")[0] # It split th string into two list elements at " "
        self.lname = value.split(" ")[1]


e=Employee()
e.a = 45 # It will run instance attribute
e.name = "Harry Khan"
print(e.fname , e.lname)
print(e.name)
e.show()