# Write file
word=input("Enter what you want to write = ")
string=word
f=open("poem.txt","w")
f.write(string)
f.close()

# Read file
f=open("poem.txt","r")
data=f.read()
if("twinkle" in data):
    print("It is present")
else:
    print("nothing")
f.close() 