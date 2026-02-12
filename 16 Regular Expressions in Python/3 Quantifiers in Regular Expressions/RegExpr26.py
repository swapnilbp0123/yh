#Program for Searching all occurences
#RegExpr26.py
import re
gd="KVKKVKKKVKV"
sp="."
matdet=re.finditer(sp,gd)
print("-"*50)
for mat in matdet:
    print("\tStart Index:{}   End Index:{}   Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)