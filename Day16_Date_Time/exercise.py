#Get the current day, month, year, hour, minute and timestamp from datetime module
from datetime import datetime
now = datetime.now()

print(now)

day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
second=now.second
timestamp = now.timestamp()

print(day, month, year, hour, minute)
print('timestamp', timestamp)

#Format the current date using this format: "%m/%d/%Y, %H:%M:%S")
Time = now.strftime("%m/%d/%Y,%H:%M:%S")
print(Time)

#Today is 5 December, 2019. Change this time string to time.
date_string = "5 December, 2019"
print("date_string =", date_string)
date_object = datetime.strptime(date_string,"%d %B, %Y")
print("date_object =",date_object)

#Calculate the time difference between now and new year.
from datetime import date

Today = date(year=2026,month=1,day=13)
New_year = date(year=2027,month=1,day=1)
Diff = New_year - Today

print("Time Left for New Year: ",Diff)

T1 = datetime(year=2026,month=1,day=13,hour=9,minute=25,second=0)
T2 = datetime(year=2027,month=1,day=1,hour=12,minute=0,second=0)
diff = T2 - T1

print("Time Left for New Year: ",diff)

#Calculate the time difference between 1 January 1970 and now.
Time2 = date(year=1970,month=1,day=1)
Time1 = date(year=2026,month=1,day=13)
Diff = Time1 - Time2

print("Time since 1 January 1970: ", Diff)

#Think, what can you use the datetime module for? 
    #Examples:
        #Time series analysis
        #To get a timestamp of any activities in an application
        #Adding posts on a blog

