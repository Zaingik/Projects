class Programmers:
    company="Microsoft"
    
    def __init__(self , name , language , salary):
        self.name=name
        self.language=language
        self.salary=salary

p = Programmers("Zain" , "Java" , "1300000")
print(p.name , p.language , p.salary , p.company)
        