string=input("Enter a string = ")

with open("myfile.txt","w") as f:
    f.write(string)


with open("myfile.txt","r") as f:
    content=f.read()
    content_New = content.replace("Donkey","######")


with open("myfile.txt","w") as f:
    f.write(content_New)



















