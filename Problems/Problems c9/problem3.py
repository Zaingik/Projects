def generatetable(n):
    table=""
    for i in range(1,11):
       table = table + f"{n} with {i} = {n*i}\n" # Means that the 
    #    current value is beeing updated

    with open(f"tables/table_{n}.txt" , "w") as f:
        f.write(table)

for i in range(2,21):
    generatetable(i) 






