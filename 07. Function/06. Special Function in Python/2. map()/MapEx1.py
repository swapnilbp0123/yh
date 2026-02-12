#Program for getting new sal list from old sal list by giving 50% Hike
#MapEx1.py
def hike(sal):
    return sal+sal*50/100
#main program
oldsallist=[100,200,300,400,500,50]
mobj=map(hike,oldsallist) # Here mobj is an object of <class, map>
print("type of mobj=",type(mobj))
#convert map object into list type
newsallist=list(mobj)
print(newsallist)