#program for accepting List of words and get a Line of Text
#ReduceEx5.py
import functools
print("Enter List of words separated by comma :")
tpl=tuple(map(str,input().split(',')))
line=functools.reduce(lambda k,v:k+" "+v,tpl)
print("Line of Text=",line)