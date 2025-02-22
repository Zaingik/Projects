def show_balance(balance):
    print(f"Your current balance is: ${balance : 2f}")
    print("******************************")

def deposit():
    amount = float(input("Enter the amount to deposit: "))
    if amount < 0:
        print("Invalid deposit amount. Please enter a positive number.")
        print("******************************")
        return 0  # Return 0 to avoid adding a negative amount to the balance
    else:
        return amount

def withdraw(balance):
    amount = float(input("Enter the amount to withdraw: "))
    if amount < 0:
        print("Invalid withdrawal amount. Please enter a positive number.")
        print("******************************")
        return 0  # Return 0 to avoid subtracting a negative amount from the balance
    elif amount > balance:
        print("Insufficient funds. Please enter a smaller amount.")
        print("******************************")
        return 0  # Return 0 to avoid withdrawing more than the available balance
    else:
        return amount
def main():

    balance = 0 # Local variable not globally defined
    is_running = True

    while is_running:
        print("******************************")
        print("     Banking Program")
        print("******************************")
        print("1.balance")
        print("2.deposit")
        print("3.withdraw")
        print("4. exit")
        print("******************************")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            show_balance(balance)
        elif choice == 2:
            balance += deposit()
        elif choice == 3:
            balance -=withdraw(balance)
        elif choice == 4:
            is_running = False
        else :
            print("Invalid choice. Please try again.")

    print("Thank you for using our banking program!")
    print("******************************")
if __name__ == "__main__":
    main()