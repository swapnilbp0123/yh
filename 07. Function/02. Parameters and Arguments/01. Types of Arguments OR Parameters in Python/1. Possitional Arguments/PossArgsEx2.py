#Program for Demonstrating the need of Posstional Arguments
#PossArgsEx2.py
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
dispstudinfo(marks=22.22,sno=500,sname="KV") # Function Call- with 3 keyword  Arguments
dispstudinfo(600,marks=45.67,sname="JH") # Function Call- with  Pos Arguments and Keyword
#dispstudinfo(sname="KT",marks=47.89,500) # Function Call- with 3 Pos Arguments
#SyntaxError: positional argument follows keyword argument
dispstudinfo(sname="KT",marks=47.89,sno=500) # Function Call- with  Pos Arguments and key word
print("-"*50)