#How to cal Diff Two dates
#DatesDiffEx4.py
from datetime import datetime,date
sd1=input("Enter employee job attended date(YYYY-MM-DD):")
sd2=input("Enter employee Last attended date(YYYY-MM-DD):")
#convert string dates into date object
d1=datetime.strptime(sd1,"%Y-%m-%d")
d2=datetime.strptime(sd2,"%Y-%m-%d")
d3=d2-d1
print("Number  days Emp Attended=",d3)