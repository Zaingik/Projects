def greatest(a,b,c):
    if(a>b and a>c):
        print(f"The greatest no. is = {a}")
    elif(b>a and b>c):
        print(f"The greatest no. is = {b}")
    elif(c>a and c>b):
        print(f"The greatest no. is = {c}")
a=int(input("Enter a = "))
b=int(input("Enter b = "))
c=int(input("Enter c = "))
greatest(a,b,c)