#Program for the concept  of Decorators--Model-1
#DecEx1.py
def  getva():  # Defined by KVR
	return float(input("Enter Any Numerical Value:"))

def squar(kvr): # outer function taking Normal function as Parameter--Decorator
	def calculation(): # inner function
			n=kvr()
			res=n**2
			return n,res
	return calculation

#Main Program
cali=squar(getva) # Function Call taking Normal Function name as Argument--Decorator Call
n,sqri=cali()
print("Square({})={}".format(n,sqri))