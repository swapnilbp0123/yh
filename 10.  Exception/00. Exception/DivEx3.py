#Program for Cal Div of Two Numbers by reading Key Board
#DivEx3.py
try:
	print("Program execution Started")
	s1=input("\tEnter First Value:")
	s2=input("\tEnter Second Value:")
	a=float(s1)   # Exception generated Statement--ValueError
	b=float(s2)    # Exception generated Statement--ValueError
	c=a/b  # Exception generated Statement--ZeroDivisionError
except (ZeroDivisionError,ValueError): # Multi exception handling block
	print("\tDON'T ENTER ZERO FOR DEN...")
	print("\tDON'T ENTER ALNUMS,STRS AND SYMBOLS")
else:
	print("---------------else block----------------")
	print("\tFirst Val={}".format(a))
	print("\tSecond Val={}".format(b))
	print("\tDiv={}".format(c))
finally:
	print("I am from finally Block")
	print("Program Execution Ended")

	