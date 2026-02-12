#Program for Demonstrating the need of Posstional Arguments
#PossArgsEx1.py
def dispstudinfo(sno,sname,marks):
	print("\t{}\t{}\t{}".format(sno,sname,marks))


#Main Program
print("-"*50)
print("\tSNO\tNAME\tMARKS")
print("-"*50)
dispstudinfo(100,"RS",45.67) # Function Call- with 3 Pos Arguments
dispstudinfo(200,"TR",25.17) # Function Call- with 3 Pos Arguments
dispstudinfo(300,"DR",75.27) # Function Call- with 3 Pos Arguments
dispstudinfo(400,"SR",42.27) # Function Call- with 3 Pos Arguments
print("-"*50)