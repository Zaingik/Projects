def main():
    try:
        a : int = int(input("Enter a number : "))
        print(a)


    except Exception as e:
        print(e)
    

    finally: # Run for both cases in function than simple print
        print("I am inside finally")

main()


