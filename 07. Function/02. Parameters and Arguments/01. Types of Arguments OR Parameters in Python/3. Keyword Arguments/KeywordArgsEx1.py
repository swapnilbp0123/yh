#Program for demonstrating the Need of Keyword Arguments
#KeywordArgsEx1.py
def dispvals(a,b,c,d):
	print("\t{}\t{}\t{}\t{}".format(a,b,c,d))

#main program
print("-"*50)
print("\tA\tB\tC\tD")
print("-"*50)
dispvals(10,20,30,40)  # Function call with Pos Arguments
dispvals(d=40,a=10,b=20,c=30)  # Function call with Key Arguments
dispvals(c=30,d=40,b=20,a=10) # Function call with Key Arguments
dispvals(10,20,d=40,c=30) # Function call with Pos Arguments and Key word args
#dispvals(d=40,c=30,10,20)---SyntaxError: positional argument follows keyword argument
dispvals(d=40,c=30,a=10,b=20) # Function call with Key Arguments
print("-"*50)