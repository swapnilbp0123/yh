#program for accepting List of Numerical values and find max element
#ReduceEx3.py
import functools
def kvrmax(k,v):
    return k if k>v else v

#main Program
print("Enter List of Values separated by comma for Finding Max:")
tpl=tuple(map(float,input().split(',')))
maxval=functools.reduce(kvrmax,tpl)
print("Sum({})={}".format(tpl,maxval))