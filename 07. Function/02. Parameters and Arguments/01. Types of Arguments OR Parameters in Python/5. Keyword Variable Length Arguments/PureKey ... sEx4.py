#Program for Demonstrating the Need of Keyword Variable Length args
#This Program will execute as it is.
#PureKeywordVarLengthArgsEx4.py
def  findTotal(sno,sname,cls,city="HYD",**submarks):
	print("="*50)
	print("\tStudent Number={}".format(sno))
	print("\tStudent Name={}".format(sname))
	print("\tStudent Class={}".format(cls))
	print("\tStudent City={}".format(city))
	if(len(submarks)==0):pass
	else:
		print("-"*50)
		print("\tSubject\t\tMarks")
		print("-"*50)
		tot=0
		for subject,marks in submarks.items():
			print("\t{}\t\t{}".format(subject,marks))
			tot=tot+marks
		print("\tTotal Marks={}".format(tot))
	print("="*50)


#Main Program
findTotal(100,"Raj Kumar","X",Telugu=80,Hindi=75,English=80,Maths=90,Science=80,social=88)
findTotal(200,"Ramesh","XII",Sanskrit=99,English=95,Maths=75,Physics=58,Chemstry=60)
findTotal(300,"Rakesh","B.Tech",OS=40,DBMS=60,NW=50,CPP=50)
findTotal(400,"Rossum","Research",city="NL")