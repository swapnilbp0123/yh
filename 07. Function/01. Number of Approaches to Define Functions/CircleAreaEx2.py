#program for accepting Radius and Cal Area by using Functions
#CircleAreaEx2.py
def getrad():
    r = float(input("Enter Radius:"))
    return r
def calarea():
    r=getrad()
    if(r<=0):
        return "Radius cannot be less than zero"
    else:
        ac=3.14*r**2
        return "Area of Circle ={}".format(ac)
def disparea():
    res=calarea()
    print(res)

#Main Program
disparea()