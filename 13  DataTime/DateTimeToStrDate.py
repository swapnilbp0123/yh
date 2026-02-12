#How to cal datetime Object into str datetime
#DateTimeToStrDate.py
from datetime import datetime
td=datetime.now()
print("Today Date={}   Type={}".format(td,type(td)))
#Convert DateTime Object into std date and time
x=str(td)
sd=datetime.isoformat(td)
print("Today Date={}   Type={}".format(sd,type(sd)))
print("Today Date={}   Type={}".format(x,type(x)))
print("-----------------------------------------------------------------")
print("Today Date indian format=",td.strftime("%d/%m/%Y %I:%M:%S"))