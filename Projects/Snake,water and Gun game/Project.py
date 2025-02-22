""" Snake Water Gun game"""
""" 
-1 for water
0 for gun
1 for snake
"""
import random
computer= random.choice([0, -1, 1])
choice=input("Enter your choice = ")
Dict={"s":1 , "w":-1 , "g":0}
num=Dict[choice]
rev_dict={1:"Snake" , -1:"Water" , 0:"Gun"}
print(f"Your choice is {rev_dict[num]} and Computer choice is {rev_dict[computer]}")
if(computer==num):
    print("Draw")
     # Make a logic by adding and
        # substracting computer and num
else:
    # if (computer==-1 and num==1): # Add=0 , Substract=-2
    #     print("You win!")
    # elif (computer==-1 and num==0): # Add=-1 , Substract=-1
    #     print("You lose!")
    # elif (computer==1 and num==-1): # Add=0 , Substract=2
    #     print("You lose!")
    # elif (computer==1 and num==0): # Add=1 , Substract=1
    #     print("You win!")
    # elif (computer==0 and num==-1): # Add=-1 , Substract=1
    #     print("You win!")
    # elif (computer==0 and num==1): # Add=1 , Substract=-1
    #     print("You lose!")
  
    # Below logic is for computer - num
    if(computer-num==-2 or computer-num==1):
        print("You win")
    
    else:
        print("You lose")






