a=int(input("Enter your age:"))
# If elif else ladder
# Independent first if statement
if(a%2==0):
    print("No. is even")
    #End of first if 

    # Start of second if
if(a>=20):
    print("You are above the age")
elif(a<0):
    print("You enter the age invalid")
elif(a==0):
    print("You enter zero") # elif and else can not be independent
else:
    print("You are below the age") # comparsion and relational operator are same
 #End of second if 