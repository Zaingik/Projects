import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars) 
key = chars.copy()

random.shuffle(key)

print(f"Char is : {chars}")
print(f"Key is : {key}")

# Enrypt the msg
plain_txt = input("Enter a plain text to enrypt= ")

encrypted_text = ""

for char in plain_txt:
    index = chars.index(char)
    encrypted_text += key[index]

print(f"Original text is : {plain_txt}")
print(f"Encrypted text is : {encrypted_text}")

# Denrypt the msg
encrypted_text = input("Enter a plain text to enrypt= ")

plain_txt = ""

for char in encrypted_text:
    index = key.index(char)
    plain_txt += chars[index]

print(f"Encrypted text is : {encrypted_text}")
print(f"Original text is : {plain_txt}")









