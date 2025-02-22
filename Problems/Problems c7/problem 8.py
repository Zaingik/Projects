"""
*
**
*** 
"""
n=int(input("Enter a number : "))
for i in range(1,n+1):
    print("*" * (i),end="") # End statement does not add a new line so all spaces are together
    print("")
