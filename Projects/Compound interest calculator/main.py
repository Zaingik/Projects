principle = 0
interest_rate = 0
time = 0

while True:
    principle = float(input("Enter the initial principal amount (positive number): "))
    if principle <= 0:
        print("Invalid input! Please enter a positive number.")
    else :
        break

while True:
    interest_rate = float(input("Enter the interest_rate (positive number): "))
    if interest_rate <= 0:
        print("Invalid input! Please enter a positive number.")
    else :
        break

while True:
    time = float(input("Enter the time (positive number): "))
    if time <= 0:
        print("Invalid input! Please enter a positive number.")
    else :
        break

total_amount = principle * (1 + interest_rate/100)**time
# 100 to make the interest rate a percentage to decimal form

print("The total amount after", time, "years will be:", round(total_amount , 2))
# print(f"The total amount after {time} years will be:", round(total_amount , 2))












