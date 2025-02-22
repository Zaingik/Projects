from functools import reduce
# Map Example
l = [1 , 4 , 5 , 6]
square = lambda x:x*x
sqlist  = map(square , l)
print(list(sqlist))

# Filter Example
def even(l):
    if(l%2 == 0):
        return True
    return False
OnlyEven = filter(even , l)
print(list(OnlyEven)) 

# Reduce Example
def sum(a , b):
    return (a + b)
mul = lambda x,y:x*y
print(reduce(sum , l)) # Run by 2 by 2
print(reduce(mul , l)) # Run by 2 by 2

    