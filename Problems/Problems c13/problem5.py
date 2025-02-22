from functools import reduce
n = [3 , 333, 45, 565 , 33 , 55]
def greater (a , b):
    if(a>b):
        return a
    return b
s = reduce(greater , n)
print(s)

