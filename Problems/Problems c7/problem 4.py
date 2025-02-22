no=int(input("Enter a no. : "))
for i in range(2,no):
    if(no%i==0):
        print("Not Prime") # At 2 it will not run
        break
else:
    print("Prime")