#Program for Demonstrating the Need of Closures
#Non-ClosureEx1.py
def  getname(sname):
	 return sname

def greet(sn):
	print("Hi {}, Good Evening".format(sname))

#Main Program
sn=getname("Rossum") # function call
greet(sn) # function call
