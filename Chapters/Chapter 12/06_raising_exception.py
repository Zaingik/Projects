a = int(input("Enter a number : "))
b = int(input("Enter a number : "))

if(b == 0):
    raise ZeroDivisionError("This is not possible : {a} / {b}")
else:
    print(f"The division is : {a/b}")
