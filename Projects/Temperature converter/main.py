temp = float(input("Enter the temperature in Celsius or Fahrenheit : "))
unit = input("Enter 'C' for Celsius or 'F' for Fahrenheit : ")
if unit == 'C' or unit == 'F'  :
    print(f"The temperature you entered is: {temp} {unit}")
if unit == 'C':
    temp = (temp * 9)/5 + 32
    print(f"Th temperature in Fahrenheit is: {round(temp, 2)} °F")
if unit == 'F':
    temp = (temp - 32) * 5/9
    print(f"The temperature in Celsius is: {round(temp, 2)} °C")
else :
    print(f"Invalid unit {unit}. Please enter 'C' or 'F'.")









