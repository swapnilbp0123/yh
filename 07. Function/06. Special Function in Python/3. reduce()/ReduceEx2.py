#program for accepting List of Numerical values and find thei sum
#ReduceEx2.py
import functools
print("Enter List of Values separated by comma:")
tpl=tuple(map(float,input().split(',')))
res=functools.reduce(lambda k,v:k+v,tpl)
print("Sum({})={}".format(tpl,res))

