#program for accepting Radius and Cal Area by using Functions
#CircleAreaEx.py
def calcirclearea():
    r=float(input("Enter Radius:"))
    if(r<=0):
        print("Radius cannot be less than zero")
    else:
        ac=3.14*r**2
        print("Area =",ac)
#Main Program
calcirclearea() # Function call