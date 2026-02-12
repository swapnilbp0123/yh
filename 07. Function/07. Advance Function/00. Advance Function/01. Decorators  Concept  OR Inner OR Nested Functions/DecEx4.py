#Program for the concept  of Decorators--Model-2
#DecEx4.py
def cube(travis):
	def  cubecal():
		n,sqvres,sqrtval=travis()
		cbval=n**3
		return n,sqvres,sqrtval,cbval
	return cubecal

def squareroot( rossum):
	def docal():
		n,sqvres=rossum()
		sqrtval=n**0.5
		return n,sqvres,sqrtval
	return docal

def square(kvr): # outer function taking Normal function as Parameter--Decorator
	def calculation(): # inner function
			n=kvr()
			res=n**2
			return n,res
	return calculation

@cube   # @cube is Called Decorator---cube(squareroot(square(getval)))
@squareroot  # @squareroot is Called Decorator---squareroot(square(getval))
@square   # @square is Called Decorator---square(getval)
def  getval():  # Defined by KVR
	return float(input("Enter Any Numerical Value:"))

#Main Program
gn,sqvres,sqrtres,cbval=getval() # Normal Function Call
print("Square({})={}".format(gn,sqvres))
print("SquareRoot({})={}".format(gn,sqrtres))
print("Cube({})={}".format(gn,cbval))