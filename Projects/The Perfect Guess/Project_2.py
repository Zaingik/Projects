import random
n=random.randint(1 , 100)
a = -1
guesses=0
while(a!=n):
    guesses+=1
    a=int(input("Guess the number : "))
    if(a>n):
        print("Enter a Lower Number Please")
    else:
        print("Enter a Higher Number Please")
print(f"You have Guessed the number {n} in {guesses} attempts")