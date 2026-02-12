#Program for Creating the Date and Time for Getting ____________________________
#DateTimeMiscInfoEx1.py
from datetime import datetime
td=datetime.now()
print("-------------------------------------------------------")
print("Current Date and Time=",td)
print("-------------------------------------------------------")
print(td.strftime("%B"))
print("-------------------------------------------------------")