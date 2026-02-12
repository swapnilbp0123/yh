#Program for Finding a First Occurence of a word 'Python'.
#RegExpr3.py
import re
gd="Python is an oop lang.Python is also fun lang"
sp="ant"
matdet=re.finditer(sp,gd) # here matdet is an object of <class, callable_ityerator>
print("-"*50)
for mat in matdet:  # here mat is an object of <class, re.match class>
    print("\tStart Index:{}   End Index: {} Value:{}".format(mat.start(),mat .end(), mat.group()))
print("-"*50)	
    