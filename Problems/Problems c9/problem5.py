string=(input("Enter a string = "))

with open("file.txt","w") as f:
    f.write(string)

l=["Donkey","bad","good"]
with open("file.txt","r") as f:
    content=f.read()
    for word in l:
        content = content.replace(word,"#" * len(word)) # In simple words, the problem is that every time the program 
        # replaces a word, it forgets the previous replacements. So, only the last word from the list gets replaced 
        # in the final result, and the earlier changes are lost.

with open("file.txt","w") as f:
    f.write(content)



















