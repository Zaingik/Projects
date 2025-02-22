"""
***
* * 
*** """



n=int(input("Enter a number : "))
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"*n,end="")  # End statement does not add a new line so all stars are together
    else:
        print("*",end="")
        print(" "*(n-2),end="")
        print("*",end="")
    print("")



