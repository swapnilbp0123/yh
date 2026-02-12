#Program for getting new sal list from old sal list by giving 50% Hike
#MapEx3.py
print("Enter list of Salaries separated by comma:")
oldsallist=[float (sal) for sal in input().split(",") if float(sal)>0]
newsallist=list(map(lambda sal:sal+sal*50/100,oldsallist))
print("---------------------------------------------")
print("Old Sal List\tNew Sal List")
print("---------------------------------------------")
for old,new in zip(oldsallist,newsallist):
    print("\t{}\t\t\t{}".format(old,new))
print("---------------------------------------------")