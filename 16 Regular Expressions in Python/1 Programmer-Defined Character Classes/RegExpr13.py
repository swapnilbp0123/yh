#Program for Searching  all except Alphabets
#RegExpr13.py
import re
gd="bDpY5Aha6@PqB#8McH2%Fs"
sp="[^A-Za-z]"
matdet=re.finditer(sp,gd)
print("-"*50)
for mat in matdet:
    print("\tStart Index:{}   End Index:{}   Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)