import datetime

now = datetime.datetime.now()
print(now)
today = datetime.date.today()
print(today)
import datetime

now = datetime.datetime.now()

print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)

print("Hour:", now.hour)
print("Minute:", now.minute)
print("Second:", now.second)
d = datetime.datetime(2026, 10, 5, 15, 30, 45)
print(d)
now = datetime.datetime.now()
print(now.strftime("%d-%m-%Y"))