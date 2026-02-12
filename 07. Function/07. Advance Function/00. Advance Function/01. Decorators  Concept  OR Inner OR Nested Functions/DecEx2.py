#Program for the concept  of Decorators--Model-2
#DecEx2.py
def square(kvr): # outer function taking Normal function as Parameter--Decorator
	def calculation(): # inner function
			n=kvr()
			res=n**2
			return n,res
	return calculation

@square   # @square is Called Decorator---square(getval)
def  getval():  # Defined by KVR
	return float(input("Enter Any Numerical Value:"))

#Main Program
gn,sqres=getval() # Normal Function Call
print("Square({})={}".format(gn,sqres))