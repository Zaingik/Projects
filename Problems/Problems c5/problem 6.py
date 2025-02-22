d={}
name=input("Enter name:")
lang=input("Enter lang:")
d.update({name:lang})
name=input("Enter name:")
lang=input("Enter lang:")
d.update({name:lang})
name=input("Enter name:")
lang=input("Enter lang:")
d.update({name:lang})
name=input("Enter name:")
lang=input("Enter lang:") # Value can be same but key cannot
d.update({name:lang})# Due to update it will update the previous one..
print(d)
