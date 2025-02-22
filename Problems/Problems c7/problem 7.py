"""
  *
 ***
*****
"""
"""
    *
   ***
  *****
 *******
**********
"""
n=int(input("Enter a number : "))
for i in range(1,n+1):
    print(" " * (n-i),end="") # For gap before *
    print("*" * (2*i-1),end="") # End statement does not add a new line so all spaces are together
    print("")


