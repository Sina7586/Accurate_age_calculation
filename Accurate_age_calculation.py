from datetime import datetime

now = datetime.now()

#You can write your birth information here
#birthday = datetime(year, month, day, hour, minute, second)
birthday = datetime(2006, 12, 13, 10, 20, 22)

age = now - birthday

days = age.days
seconds = age.seconds
hours = seconds // 3600
minutes = (seconds % 3600) // 60
seconds = seconds % 60
years = days // 365
months = (days % 365) // 30
days_left = (days % 365) % 30

print(f"You are approximately {years} years, {months} months, {days_left} days, {hours} hours, {minutes} minutes, and {seconds} seconds old, Be happy about it ;)")

#Sina Afshar
#github --> @Sina7586
