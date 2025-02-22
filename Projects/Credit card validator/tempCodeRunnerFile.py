
# Highest number in card is 9

# Step 1:
sum_odd_values =  0
sum_even_values =  0
total = 0

card_number = input("Enter card number = ")

card_number = card_number.replace("-" , "")

card_number = card_number.replace(" ", "")
card_number = card_number[::-1]
print(card_number)
print("Step end.........")

# Step 2:
# Where places are odd , indices are even and vice versa
# Places start at 1 and index at 0
# Add places of odd like 1 3 5
# After reverse remain odd place
for x in card_number[::2]:
    sum_odd_values += int(x)
    print(sum_odd_values)
print("Step end.........")
# Step 3:
# Add places of even
for x in card_number[1 :: 2] :
    x = int(x) * 2
    print(x)
    print("Step end.........")
    if x >= 10:
        sum_even_values += (1 + (x % 10))
        print("Step end.........")
        print(sum_even_values)
    else:
        sum_even_values += x
        print(sum_even_values)
        print("Step end.........")

# Step 4:
total = sum_odd_values + sum_even_values
print(total)
print("Step end.........")
# Step 5:
if total % 10 == 0:
    print("Valid")
else:
    print("Invalid")



