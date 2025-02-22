word=input("Type data = ")
content=input("Type data = ")

with open("mydoc.txt","w") as f:
    f.write(word)

with open("mydoc_c.txt","w") as f:
    f.write(content)

with open("mydoc.txt","r") as f:
    data1=f.read()

with open("mydoc_c.txt","r") as f:
    data2=f.read()

if(data1==data2):
    print("Data is same")
else:
    print("Data is not same")











