#Program for Demonstrating Iterators
#IterEx3.py
import sys
x={10,"Rossum",23.45,True} # OR  x=frozenset({10,"Rossum",23.45,True})
print("Content of x={} and Type={}".format(x,type(x)))
#Convert Iterable Object into Iterator by using iter()
print("-----------------------------------------------------------")
itrobj=iter(x)
print("Type of itrobj=",type(itrobj))
for val in x:
	print(val)
