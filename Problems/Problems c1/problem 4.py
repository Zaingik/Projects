import os

# Get the list of files and directories in the current directory
current_directory = '/'
contents = os.listdir(current_directory)

# Print each item in the directory
for item in contents:
    print(item)
