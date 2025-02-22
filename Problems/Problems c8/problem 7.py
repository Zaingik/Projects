def remove(l,word):
    n=[]
    for name in l:
        if (name!=word): # It returns empty n for equal 
            n.append(name.strip(word))
    return n
l=["Zain","Zakwan","Arham","Jutt","an"]# Strip is a function of string it only
# remove leading or trailing specified word not list can not applied directly on list
word=input("Enter the word to remove = ")
print(remove(l,word))

