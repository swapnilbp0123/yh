#Prtogram for Finding a word 'Python' in given data
#RegExpr1.py
import re
gd="Python is  an oop lang.Python is also fun lang "
sp="Python"
words=re.findall(sp,gd) # words=["Python","Python"]
if(len(words)!=0):
    print("\tSearch is Sucessful")
    print("\t'{}' Found {} Time(s)".format(sp,len(words)))
else:
    print("\tSearch is Un-Sucessful")
    print("\t'{}'  Not Found ".format(sp))