#Program for Demonstrating Iterators
#IterEx1.py
import sys
x=[10,"Rossum",23.45,True]
print("Content of x={} and Type={}".format(x,type(x)))
#Convert Iterable Object into Iterator by using iter()
print("-----------------------------------------------------------")
itrobj=iter(x)
print("Type of itrobj=",type(itrobj))
"""try:
	print(next(itrobj))
	print(next(itrobj))
	print(next(itrobj))
	print(next(itrobj))
	print(next(itrobj))
except StopIteration:
	sys.exit()"""
#	OR
while(True):
	try:
		print(next(itrobj))
	except StopIteration:
		break
