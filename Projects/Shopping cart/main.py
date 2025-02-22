foods = []
prices = []
total_price = 0
while True:
    food = input("Enter a food item (or 'quit' to stop): ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"Enter the price of {food}:  $"))
        foods.append(food)
        prices.append(price)


print("------Your Cart-------")
for food in foods:
    print(food , end = " ")
for price in prices:
    total_price += price

print()
print(f"Total price: ${total_price:.2f}")



