# Recurrsion call itself
"""
factorial n=n*factoral(n-1)
"""
def factorial(n):
    if(n==1 or n==0):
        return 1
    return n*factorial(n-1)    
a=int(input("Enter a value = "))
print(f"The factorial of no = {factorial(a)}")



