#Program for Searching  all except Digits
#RegExpr17.py
import re
gd="bDpY5Aha6@PqB#8McH2%Fs"
sp=r"\D"
matdet=re.finditer(sp,gd)
print("-"*50)
for mat in matdet:
    print("\tStart Index:{}   End Index:{}   Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)