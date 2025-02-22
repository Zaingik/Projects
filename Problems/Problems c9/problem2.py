import random

def game():
    print("You are playing the game")
    score=random.randint(1,62)
    print(f"Your score is = {score}")
    with open("hiscore.txt","r") as f:
        hiscore=f.read()
        if(hiscore==""):
            hiscore=int(0)
        else:
            hiscore=int(hiscore)
    print(type(hiscore)) # int
    print(type(score)) # int
    if(score>hiscore):
        hiscore=score
        with open("hiscore.txt","w") as f:
            f.write(str(hiscore))
            return hiscore
game()

        

           
           