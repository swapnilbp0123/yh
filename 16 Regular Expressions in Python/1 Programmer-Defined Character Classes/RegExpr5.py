#Program for Searching  all  except 'a' or 'b' or 'c' Only
#RegExpr5.py
import re
gd="bDpY5Aha6@PqB#8McH2%Fs"
sp="[^abc]"
matdet=re.finditer(sp,gd)
print("-"*50)
for mat in matdet:
    print("\tStart Index:{}   End Index:{}   Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)