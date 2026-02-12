#Program for Demonstrating the need of globals()
#In this program,we are using Global Variable Names and Local Variable Names are Different.
#GlobalsFunEx1.py
a=10
b=20
c=30
d=40  # Here a,b,c,d are Called Global Variables
def operations():
	x=100
	y=200
	z=300
	k=400  # Here x,y,z,k are Called Local Variables
	res=a+b+c+d+x+y+z+k
	print("Result=",res)

#main program
operations() # Function Call