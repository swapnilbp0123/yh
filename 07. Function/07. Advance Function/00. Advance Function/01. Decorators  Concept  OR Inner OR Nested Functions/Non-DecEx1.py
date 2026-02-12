#Program for Cal Various Numerical Cal by using Normal functions (Without Decorators)
#Non-DecEx1.py
def  getval():  # Defined by KVR
	return 5
def  square():											#Swapnil asked sir give square of 5
	n=getval()
	res=n**2
	print("Square({})={}".format(n,res))
def 	squareroot():										#sakeeb asked sir give square root of 5
	n=getval()
	res=n**0.5
	print("SquareRoot({})={}".format(n,res))
def cube():											#Vishnu asked sir give cube of 5
	n=getval()
	res=n**3
	print("Cube({})={}".format(n,res))

#Main Program
square()
squareroot()
cube()