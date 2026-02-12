#program for Demonstrating the need of Closures
#ClosureEx1.py
def  getname(sname):
	print("Outer Function: Hello {}".format(sname))
	def  greet():
		print("\tInner Function:Hi {}, Good Evening".format(sname))
	return greet


#Main Program
grt=getname("Rossum")
grt() 
grt()
grt()