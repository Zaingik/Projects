import random
def spin_row():
    symbols = ["👏", "💋", "❤", "🎈", "🤣","😂"]
    
    return [random.choice(symbols) for _ in range(3)]
    
def print_row(row):
    print("********************************")
    print(" | ".join(row))
    print("********************************")

def get_payout(row , bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "👏":
            return bet * 10
        elif row[0] == "💋":
            return bet * 5
        elif row[0] == "❤":
            return bet * 3
        elif row[0] == "🤣":
            return bet * 2
        elif row[0] == "😂":
            return bet * 4
    return 0

def main():
    balance = 100
    print("Welcome to Python Slots")

    while balance > 0:
        print(f"Current Balance : ${balance}")
        bet = input("Enter your bet (0 to quit): ")
        
        if not bet.isdigit():
            print("Invalid input. Please enter a numeric value.")
            continue
        
        bet = int(bet)

        if bet > balance:
            print(f"Insufficient funds. You have ${balance} remaining.")
            continue
        
        if bet <= 0:
            print("Bet must be positive")
            continue

        balance -= bet

        row = spin_row() # Return the row as list
        print("Spinning.....\n")
        print_row(row)
        payout = get_payout(row , bet)

        if payout > 0:
            balance += payout
            print(f"Congratulations! You won ${payout}. Your new balance is ${balance}.")
        else:
            print("Sorry, you didn't win anything. Your balance remains unchanged.")

        play_again = input("Do you want to continue(Y/N) =")

        if play_again.lower() != "y":
            break
        
    print("Thank you for playing!")



if __name__ == '__main__':
    main()

    








