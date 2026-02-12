#program for Demonstrating the need of Closures
#ClosureEx7.py
def   operation(a=10):   # here 'a' is Called formal parameter
		b=1 # here 'b' is Called Local Variable for outer function and it is global var for inner function
		def calculation(c): # Here 'c'  is called Formal 
			nonlocal b
			res=a+b+c
			print("result(a={} b={} c={})={}".format(a,b,c,res))
			b=b+1
		return calculation

#main Program
calc=operation()
for i in range(100,106):
	calc(i)
