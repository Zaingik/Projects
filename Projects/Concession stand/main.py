menu = {"pizza" : 4.67 ,
        "banana" : 2.45 ,
        "hamburger" : 4.67 ,
        "apple" : 3.78 ,
        "orange" : 2.99 ,
        "salad" : 3.45 ,
        "steak" : 9.99 ,
        "chicken" : 6.99 }

print("------------Welcome to the Menu!----------------")
cart = []
total = 0

for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("-----------------------------------")
while True:
    food = input("Enter the food: ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("----------------Your Order-------------------")
for food in cart:
    total += menu.get(food)
    print(food.upper() , end = " ")

print()
print(f"Your total : ${total : .2f}")













