a= int(input("Enter the vlue:"))
b=int(input("Enter the value:"))
c=input("Enter the Process:")

if(c=='+'):
    print("\t Result of  value {}+{}={}".format(a,b,a+b))
elif(c=='-'):
    print("\t Result of value {}-{}={}".format(a,b,a-b))
elif(c=='*'):
    print("\t Result of value {}*{}={}".format(a,b,a*b))
elif(c=='/'):
    print("\t Result of value {}/{}={}".format(a,b,a/b))
elif(c=='**'):
    print("\t Result of value {}**{}={}".format(a,b,a**b))
elif(c=='%'):
    print("\t Result of value {}%{}={}".format(a,b,a%b))
else:
    print("\t completed the Process")
