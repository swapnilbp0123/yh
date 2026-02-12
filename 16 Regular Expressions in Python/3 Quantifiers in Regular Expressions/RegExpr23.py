#Program for Searching  One K OR More Ks
#RegExpr23.py
import re
gd="KVKKVKKKVKV"
sp="K+"
matdet=re.finditer(sp,gd)
print("-"*50)
for mat in matdet:
    print("\tStart Index:{}   End Index:{}   Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)