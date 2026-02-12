#Program for Finding a First Occurence of a word 'Python'.
#RegExpr2.py
import re
gd="PythonPython is an oop lang.Python is also fun lang"
sp="Python"
res=re.search(sp,gd) # here res is an object of either <class,re.match> or <class, NoneType>
if(res!=None):
    print("\tSearch is Sucessful")
    print("\tStart Index:{}".format(res.start()))
    print("\tEnd Index:{}".format(res.end()))
    print("\tValue:{}".format(res.group()))
else:
    print("\tSearch is Un-Sucessful")
    print("\t'{}'  Not Found ".format(sp))