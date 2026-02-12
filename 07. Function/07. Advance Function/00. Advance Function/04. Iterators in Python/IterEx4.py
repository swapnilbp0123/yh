#Program for Demonstrating Iterators
#IterEx4.py
x={1:"Python",2:"C",3:"C++",4:"DSA"}
print("Content of x={} and Type={}".format(x,type(x)))
#Convert Iterable Object into Iterator by using iter()
print("-----------------------------------------------------------")
itrobj=iter(x)
print("Type of itrobj=",type(itrobj))
for k in itrobj:
	print("{}--->{}".format(k,x[k]))