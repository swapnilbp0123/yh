#program for accepting List of Numerical values and find thei sum
#ReduceEx1.py
import functools
def kvrsum(k,v):
    return k+v
#main Program
print("Enter List of Values separated by comma:")
tpl=tuple(map(float,input().split(',')))
res=functools.reduce(kvrsum,tpl)
print("Sum({})={}".format(tpl,res))
