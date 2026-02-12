#Program for Demonstrating the Need of Keyword Variable Length args
#This Program will not execute as it is Program PVM Performs Interpretation Process and It Remember Latest Function Definition Only
#KeywordVarLengthArgsEx1.py
def disp(sno,sname,marks,colname) : # Function Def-1
	print(sno,sname,marks,colname)
def disp(eno,ename,sal) : # Function Def-2
	print(eno,ename,sal) 
def disp(tno,tname,sub1,sub2,sub3) : # Function Def-3
	print(tno,tname,sub1,sub2,sub3)

#Main Program
disp(sno=10,sname="RS",marks=44.44,colname="JNTU") # Function Call-1 with 4 Keyword args
disp(eno=100,ename="TR",sal=34.44) # Function Call-2 with 3 Keyword args
disp(tno=200,tname="JH",sub1="PYTHON",sub2="Java",sub3="DSA") # Function Call-3 with 5 Keyword args
