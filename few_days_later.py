'''Program to skip few days .given, from a date already provided'''

days=[0,31,28,31,30,31,30,31,31,30,31,30,31]
date=int(input("Enter the date:"))
month=int(input("Enter the month:"))
year=int(input("Enter the year:"))
no_of_days=int(input("Enter the no of days to be skipped:"))
if month<13 and month>0:
    if 0< date < days[month]:
        if year%400==0 or (year%4==0 and year%100!=0):
            days[2]+=1
            print(days)
        else:
            days[2]=28
        no_of_days+=date
        while no_of_days>days[month]:
            no_of_days-=days[month]
            month+=1
            if month==13:
                month=1
                year+=1
                if year%400==0 or (year%4==0 and year%100!=0):
                    days[2]=29
                else:
                    days[2]=28
    print(no_of_days,'/',month,'/',year)
else:
    print("Enter a valid month")   
         