operator = input("Enter an operator that you want to perform (+ , - , * , /) = " )
a = float(input("Enter a first number = " ))
b = float(input("Enter a Second number = " ))

if (operator == "+"):
    result = a + b
elif (operator == "-"):
    result = a - b
elif (operator == "*"):
    result = a * b
elif (operator == "/"):
    result = a / b
else :
    print(f"The {operator} is not a valid one")
print(f"The result of the operation is = {round(result , 2)}")






