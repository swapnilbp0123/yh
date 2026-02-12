#program for Demonstrating the need of Closures
#ClosureEx5.py
def   operation(a=10):   # here 'a' is Called formal parameter
		b=1 # here 'b' is Called Local Variable
		def calculation(c): # Here 'c'  is called Formal 
			res=a+b+c
			print("result(a={} b={} c={})={}".format(a,b,c,res))
		return calculation

#main Program
calc=operation()
calc(100)
calc(101)
calc(102)

