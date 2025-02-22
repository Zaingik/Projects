class Employee:
    company= "ITC"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")
# class Programmers:
#       company= "ITC info tech"
#       def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

#       def showLanguage(self):
#           print(f"Th name is {self.name} and the language is {self.language}")
class Programmers(Employee):
    company= "ITC info tech"

    def showLanguage(self):
        print(f"Th name is {self.name} and the language is {self.language}")


a=Employee()
b=Programmers()

print(a.company , b.company)
