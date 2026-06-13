# Topic: Dates and times
# Source: TUTORIAL4.py, lines 1026-1057
# Purpose: datetime.date, datetime.time, datetime.datetime.now(), strftime(), and comparing datetimes.
# Note: Original code/comments preserved. Only this header was added.

# Dates & Times

import datetime
# Aceess the dattime method and call in different methods.

date =  datetime.date(2025, 1, 2)
today = datetime.date.today()

time = datetime.time(12, 30, 45)
now = datetime.datetime.now() # within the datetime module we are accessing the datetime class, and now() method.

# stringformating the date and time --> format specifiers:
# %Y --> year with century as a decimal number 
# %m --> month as a zero-padded decimal number
# %d --> day of the month as a zero-padded decimal number, etc.
now = now.strftime("%H:%M:%S on %B %d, %Y")


target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 45)
current_datetime = datetime.datetime.now()

if target_datetime > current_datetime:
    print("The target date and time is in the future.")

else:
    print("The target date and time is in the past.")

# print(date)
# print(today)
# print(time)
# print(now)
