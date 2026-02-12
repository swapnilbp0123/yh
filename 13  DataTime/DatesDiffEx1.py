#How to cal Diff Two dates
#DatesDiffEx1.py
from datetime import datetime,date
d1=datetime(2025,1,1,16,30,45) # Here d1 is an object <class, datetime.datetime>
d2=datetime(2025,6,1,17,30,45) # Here d2 is an object <class, datetime.datetime>
#Find the Diff Between Two dates
d3=d2-d1 # here d is an objct of <class, datetime.timedelta>
print("Diff between two dates in terms of days=",d3)
print("------------------------------OR------------------------------------")
d4=date(2025,1,1) # Here d1 is an object <class, datetime.datetime>
d5=date(2025,6,1) # Here d2 is an object <class, datetime.datetime>
#Find the Diff Between Two dates
d6=d5-d4 # here d is an objct of <class, datetime.timedelta>
print("Diff between two dates in terms of days=",d6)
print(type(d3),type(d6))
