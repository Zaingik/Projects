class Number:
    def __init__(self,n):
        self.n=n
    
    def __add__(self,num): # In class every thing is to b defined
        return self.n + num.n
    
n = Number(1)
m= Number(2)

print(n + m)
# no=int(input(f"Enter = "))    
# a=Number(no)
# b=Number(no)

# print(a + b)

