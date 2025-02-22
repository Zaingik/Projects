# Multitasking
import threading
import time

def walk_dog(first , last):
    time.sleep(5)
    print(f"Finished walking the dog {first} {last}!")

def take_out_trash():
    time.sleep(3)
    print("Finished taking out the trash!")

def get_mail():
    time.sleep(2)
    print("Finished getting mail!")

chore_1 = threading.Thread(target=walk_dog , args=("Scooby" , "Doo")) # Tuples

chore_2 = threading.Thread(target=take_out_trash)

chore_3 = threading.Thread(target=get_mail)

chore_1.start()
chore_2.start()
chore_3.start()

chore_1.join()
chore_2.join()
chore_3.join()

print("All chores have been completed!")



