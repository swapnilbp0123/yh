#Program for getting new sal list from old sal list by giving 50% Hike
#MapEx2.py
def hike(sal):
    return sal+sal*50/100
#main program
oldsallist=[100,200,300,400,500,50]
newsallist=list(map(hike,oldsallist))
print("---------------------------------------------")
print("Old Sal List\tNew Sal List")
print("---------------------------------------------")
for old,new in zip(oldsallist,newsallist):
    print("\t{}\t\t\t{}".format(old,new))
print("---------------------------------------------")