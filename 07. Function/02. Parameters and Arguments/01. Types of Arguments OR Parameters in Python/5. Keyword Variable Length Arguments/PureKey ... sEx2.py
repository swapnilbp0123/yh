#Program for Demonstrating the Need of Keyword Variable Length args
#This Program will execute as it is.
#PureKeywordVarLengthArgsEx2.py
def disp(**kvr):#  Here **kvr is called Keyword variable length arg and whose type is <class,dict>
	print("-"*50)
	if(len(kvr)==0):
		print("\tThere is no Key word variable length args")
	else:
		for k,v in kvr.items():
			print("\t{}-->{}".format(k,v))
	print("-"*50)
#Main Program
disp(sno=10,sname="RS",marks=44.44,colname="JNTU") # Function Call-1 with 4 Keyword args
disp(eno=100,ename="TR",sal=34.44) # Function Call-2 with 3 Keyword args
disp(tno=200,tname="JH",sub1="PYTHON",sub2="Java",sub3="DSA") # Function Call-3 with 5 Keyword args
disp(cid=300,cname="KV")
disp()
