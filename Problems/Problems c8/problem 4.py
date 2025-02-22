"""
sum(1)=1
sum(2)=2+1
sum(3)=3+2+1
sum(n)=n+(n-1)
"""
def sum(n):
    if(n==1):
        return 1 # Base condition to stop it from infinite
    return sum(n-1)+n
n=int(input("Enter a number = "))
print(f"The sum of the no = {sum(n)}")