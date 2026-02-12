#How to cal Diff Two dates
#DatesDiffEx2.py
from datetime import datetime,date
sd1="2025-1-1"
sd2="1/7/2025"
#convert string dates into date object
d1=datetime.strptime(sd1,"%Y-%m-%d")
d2=datetime.strptime(sd2,"%d/%m/%Y")
d3=d2-d1
print("Diff between two dates in terms of days=",d3)