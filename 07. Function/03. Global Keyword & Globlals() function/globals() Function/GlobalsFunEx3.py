#Program for Demonstrating the need of globals()
#GlobalsFunEx3.py
a=10
b=20  # Here a,b are Called Global Variables
def operations():
	d=globals() # Here d is an object of <class,dict> and It contains Global Names as Keys and Global Variable values as Values
	print("-"*50)
	print("Visisble and invisible Global Variables")
	print("-"*50)
	for gvn,gvv in d.items():
		print("{}-->{}".format(gvn,gvv))
	print("-"*50)
	print("Visisble Global Variables--Way-1")
	print("-"*50)
	print("Global Var a=",d['a'])
	print("Global Var b=",d['b'])
	print("-"*50)
	print("Visisble Global Variables--Way-2")
	print("-"*50)
	print("Global Var a=",d.get('a'))
	print("Global Var b=",d.get('b'))
	print("-"*50)
	print("Visisble Global Variables--Way-3")
	print("-"*50)
	print("Global Var a=",globals().get('a'))
	print("Global Var b=",globals().get('b'))
	print("-"*50)
	print("Visisble Global Variables--Way-4")
	print("-"*50)
	print("Global Var a=",globals()['a'])
	print("Global Var b=",globals()['b'])
	print("-"*50)



	
#main program
operations() # Function Call