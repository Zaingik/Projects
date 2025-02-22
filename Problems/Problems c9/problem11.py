import os



import shutil

word=input("Type data = ")
with open("old.txt","w") as f:
    f.write(word)
    
# Copy a file from source to destination
shutil.copy("old.txt", "python_rename.txt")    

# Remove a file
os.remove('old.txt')