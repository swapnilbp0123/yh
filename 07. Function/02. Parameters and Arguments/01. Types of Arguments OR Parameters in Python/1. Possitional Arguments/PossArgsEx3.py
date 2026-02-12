#Program for Demonstrating the need of Posstional Arguments
#PossArgsEx3.py
def dispstudinfo(sno,sname,marks,crs):
	print("\t{}\t{}\t{}\t{}".format(sno,sname,marks,crs))

#Main Program
print("-"*50)
print("\tSNO\tNAME\tMARKS\tCOURSE")
print("-"*50)
dispstudinfo(100,"RS",45.67,"PYTHON") # Function Call- with 3 Pos Arguments
dispstudinfo(200,"TR",25.17,"PYTHON") # Function Call- with 3 Pos Arguments
dispstudinfo(300,"DR",75.27,"PYTHON") # Function Call- with 3 Pos Arguments
dispstudinfo(400,"SR",42.27,"PYTHON") # Function Call- with 3 Pos Arguments
print("-"*50)