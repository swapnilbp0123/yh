#program for Adding Two Numbers By using functions
#ApproachEx4.py
#INPUT      : Taking Input In Function Body
#PROCESS    : Done in Function Body
#OUTPUT     : Giving Back to Function Call
def addop():
    # Take the Input inside of Function Body
    a = float(input("Enter First Value:"))
    b = float(input("Enter Second Value:"))
    # Do the Process the in Function body
    c = a + b
    #give result back to function call
    return a,b,c

#main Program
a,b,res=addop() # Function Call with Multi line assignment
print("Sum({},{})={}".format(a,b,res))
print("-----------------------------------------")
res=addop() # Function Call with single line assignment
#here res is an object of <class, tuple>
print("Sum({},{})={}".format(res[0],res[1],res[2]))