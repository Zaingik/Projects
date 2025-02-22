def divisible5 (n):
    if(n%5==0):
        return True
    return False
a = [3 , 333, 45, 56564 , 33 , 55]
s = list(filter(divisible5 , a))
print(s) 