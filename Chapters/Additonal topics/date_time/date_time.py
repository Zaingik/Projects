import datetime

# Create a specific date
date = datetime.date(2024, 12, 31)
print("Specific Date:", date)

# Get today's date
today = datetime.date.today()
print("Today's Date:", today)

# Create a specific time instance
time = datetime.time(12, 30, 1)
print("Specific Time:", time)

# Get the current date and time
now = datetime.datetime.now()
print("Current Date and Time:", now)

now = now.strftime("%H:%M:%S %Y-%m-%d ")
print("Current Time:", now)

target_date = datetime.datetime(2030 , 12, 31 , 12 , 31 , 2)
current_date = datetime.datetime.now()

if current_date > target_date:
    print("The target date has already passed.")

else:
    print ("The target date has not already passed.")