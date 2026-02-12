#Progaram for demonstrating the need of generator
#GenEx1.py
def kvrrange(Val):
	Start=1
	while(Start<=Val):
		yield  Start
		Start=Start+1


#Main Program
r=kvrrange(6)  # Function Call--here 'r' is an object <class, 'generator'>
#To get the value from generator-we use next(genator object)
print(next(r))
print(next(r))
print(next(r))
print(next(r))
print(next(r))
print(next(r))