#program for Demonstrating the need of Closures
#ClosureEx3.py
def  getname(sname): # Outer Function --Enclosing Function
	print("Outer Function: Hello {}".format(sname))
	def  greet(pname):  # Inner function--called Closure OR Enclosed Function
		print("\tInner Function:Hi {}, Good Evening by {}".format(sname,pname))
	greet("KVR")
	greet("Vishnu")
	greet("Abhishek")


#Main Program
getname("Rossum")
