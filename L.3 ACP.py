mood = input("Enter your current mood:")

temp = float(input("Enter your current body temperature C:"))




if temp > 37:
    print("You should go to a doctor!")




if temp > 35:
    print("Just relax")
else:
    print("Take a deep breath and socialize")




if temp > 37:
    print("You may have a fever! stay home")
elif temp > 35:
    print("This is normal temperature so you are okay!")
elif temp > 15:
    print("Go to a doctor this is too low")
else:
    print("body temperature:Cold - go to a doctor!")




import datetime

import calendar

now = datetime.datetime.now()

print("City", city)

print("Time now", now)

print(calendar.calendar(now.year))
