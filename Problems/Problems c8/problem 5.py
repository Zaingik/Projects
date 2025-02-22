def pattern(n):
    if(n==0):
        return
    print("*" * n,end="")
    print("\n",end="")
    n=n-1
    pattern(n) # We are using it again and again
n=int(input("Enter a no = "))
pattern(n)