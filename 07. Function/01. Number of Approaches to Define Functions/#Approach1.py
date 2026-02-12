#Approach1.py
def addop(a,b): # Here a,b are called formal Parameters
    c=a+b  # Here c is local Variable
    return c

#Main Program

res=addop(100,200) # Function Call
print("Sum=",res)
print("------------------------------")
c=addop(-10,-20) # Function Call
print("Sum=",c)