#program for accepting List of Numerical values and find max element
#ReduceEx4.py
import functools
print("Enter List of Values separated by comma for Finding Max:")
tpl=tuple(map(float,input().split(',')))
maxval=functools.reduce(lambda k,v: k if k>v else v,tpl)
print("Sum({})={}".format(tpl,maxval))


