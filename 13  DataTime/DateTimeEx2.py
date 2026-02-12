#Program for Getting Current Date
#Get Year,Month,day,hour,minute, seconds and micro seconds
#DateTimeEx2.py
from datetime import datetime 
td=datetime.now()
print("Today date and time=",td)
print("\tYear=",td.year)
print("\tMonth=",td.month)
print("\tDay=",td.day)
print("\tHours=",td.hour)
print("\tMinutes=",td.minute)
print("\tSeconds=",td.second)
print("\tMicro seconds=",td.microsecond)

