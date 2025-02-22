a = 89 # Global

def fun():
    global a
    a=3
    print(a)

fun()
print(a)