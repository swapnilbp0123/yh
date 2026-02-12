#Program for Demonstrating the need of globals()
#In this program,we are using Global Variable Names and Local Variable Names are Same.
#GlobalsFunEx2.py
a=10
b=20
c=30
d=40  # Here a,b,c,d are Called Global Variables
def operations():
	a=100
	b=200
	c=300
	d=400  # Here a,b,c,d are Called Local Variables
	res=a+b+c+d+globals()['a']+globals()['b']+globals().get('c')+globals().get('d')
	print("Result=",res)

#main program
operations() # Function Call