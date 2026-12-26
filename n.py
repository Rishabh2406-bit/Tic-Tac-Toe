from datetime import date

days = [31,28,31,30,31,30,31,31,30,31,30,31]

months = ['January','February','March','April','May','June',
          'July','August','September','October','November','December']

today = date.today()

print(today)

year =2024#today.year
mon = today.month
day = today.day

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    days[1] += 1

print(days)