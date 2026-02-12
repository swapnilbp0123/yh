#Program for Demonstrating the need of Variable Length  Arguments
#This Program will not execute as it is
#PureVarLengthArgsEx4.py
def  disp(sno,sname,marks,*kvr1,city="HYD"): 
	print("-"*50)
	print("Student Number={}".format(sno))
	print("Student Name={}".format(sname))
	print("Student Marks={}".format(marks))
	print("Student City={}".format(city))
	if(len(kvr1)==0):pass
	else:
		s=0
		for val in kvr1:
			print("\t{}".format(val))
			s=s+val
		else:
			print("Sum={}".format(s))

#Main Program
disp(100,"RS",45.67,10,20,30,40,50) # Function Call-1 with 5 Pos Args
disp(200,"TR",33.33,10,20,30,40) # Function Call-2 with 4 Pos Args
disp(300,"DR",22.22,10,20,30) # Function Call-3 with 3 Pos Args
disp(400,"SR",10,20) # Function Call-4 with 2 Pos Args
disp(500,"SS",22.11,10) # Function Call-5 with 1 Pos Args
disp(600,"JH",44.44) # Function Call-5 with 0 Pos Args
#disp(700,"MC",11.11,city="NL",1.2,2.3,3.4,5.6)---SyntaxError: positional argument follows keyword argument
disp(700,"MC",11.11,1.2,2.3,3.4,5.6,city="NL")