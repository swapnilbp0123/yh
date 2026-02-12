#program for Demonstrating the need of Closures
#ClosureEx5.py
import calendar as c
def  yearvalue(year=2025): # Outer Function --Enclosing Function
	print("Outer Function Executes Only Once")
	def getmonth(mno): # Inner function---closure OR Enclosed Function
		print("---------------------------------------------")
		print(c.month(year,mno))
	return getmonth

#main program
gm=yearvalue()
for i in range(1,13):
	gm(i)
