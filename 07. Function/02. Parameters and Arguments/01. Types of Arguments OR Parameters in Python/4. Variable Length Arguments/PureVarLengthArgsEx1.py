#Program for Demonstrating the need of Variable Length  Arguments
#This Program will not execute as it is
#PureVarLengthArgsEx1.py
def  disp(*swapnil): # here *kvr is Called Variable length  argument and kvr type is called <class,tuple>
	print(swapnil,type(swapnil),len(swapnil))


#Main Program
disp(10,20,30,40,50) # Function Call-1 with 5 Pos Args
disp(10,20,30,40) # Function Call-2 with 4 Pos Args
disp(10,20,30) # Function Call-3 with 3 Pos Args
disp(10,20) # Function Call-4 with 2 Pos Args
disp(10) # Function Call-5 with 1 Pos Args
disp() # Function Call-5 with 0 Pos Args