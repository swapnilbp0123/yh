#program for Demonstrating the need of Closures
#ClosureEx2.py
def  getname(sname):
	print("Outer Function: Hello {}".format(sname))
	def  greet(pname):
		print("\tInner Function:Hi {}, Good Evening by {}".format(sname,pname))
	return greet

#Main Program
grt=getname("Rossum")
grt("KVR") 
grt("Abishek")
grt("Vishnu")