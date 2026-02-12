#Program for Cal Div of Two Numbers by reading Key Board
#DivEx1.py
print("Program execution Started")
s1=input("\tEnter First Value:")
s2=input("\tEnter Second Value:")
#convert s1 and s2 into float type
a=float(s1)   # Exception generated Statement--ValueError
b=float(s2)    # Exception generated Statement--ValueError
print("\tFirst Val={}".format(a))
print("\tSecond Val={}".format(b))
c=a/b  # Exception generated Statement--ZeroDivisionError
print("\tDiv={}".format(c))
print("Program Execution Ended")