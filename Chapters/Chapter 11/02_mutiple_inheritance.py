class Employee:
    company= "ITC"
    name = "Zain"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

class Coder:
    language = "Python"
    def print(self):
        print(f"Here is your language {self.language}")

class Programmers(Coder , Employee):
    company= "ITC info tech"

    def showLanguage(self):
        print(f"The name is {self.name} and the language is {self.language}")

a=Employee()
b=Programmers()

print(a.company , b.company)
a.show()
b.showLanguage()
b.print()
