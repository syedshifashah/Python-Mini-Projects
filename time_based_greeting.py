import time
current_hour=time.localtime().tm_hour
if current_hour<12:
    print("Good Morning")
elif current_hour <17:
    print("Good Afternoon")
else:
    print("Good Evening")


#interactive program
current_hour=int(input("Enter the current hour(0-23)"))
if current_hour<12:
    print("Good Morning")
if current_hour <17:
    print("Good Afternoon")
else:
    print("Good evening")
