email = input("Enter your email address: ")

Index = email.index("@")
username = email[:Index]

domain = email[Index + 1:]

print(f"Username: {username}")

print(f"Domain: {domain}")









