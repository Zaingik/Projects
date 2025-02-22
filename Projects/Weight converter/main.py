weight = float(input("Enter your weight: "))
unit = input("Enter a unit in Kg or Lbs (K or L): ")
if unit == "K" or unit == "L":
    print(f"The weight you entered is : {weight} {unit}")
if unit == "K":
    weight = weight * 2.205
    unit = "Lbs"
    print(f"Your weight is : {weight} {unit}")
elif unit == "L":
    weight = weight / 2.205 
    unit = "Kgs"
    print(f"Your weight is : {weight} {unit}")
else:
    print(f"{unit} unit 1was in invaild")























