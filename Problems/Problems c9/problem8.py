word=input("Type data = ")

with open("this.txt","w") as f:
    f.write(word)

with open("this.txt","r") as f:
    data=f.read()

with open("this_copy.txt","w") as f:
    f.write(data)










