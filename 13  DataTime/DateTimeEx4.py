#Program for Getting Current Date
#DateTimeEx4.py
import datetime
td=datetime.date.today()
print("Today Date=",td) # Today Date= 2025-11-01
print("\tYear=",td.year)
print("\tMonth=",td.month)
print("\tDay=",td.day)
"""print("\tHours=",td.hour)
print("\tMinutes=",td.minute)
print("\tSeconds=",td.second) ------------------->can't access
                            AttributeError: 'datetime.date' object has no attribute 'hour'
print("\tMicro seconds=",td.microsecond)"""