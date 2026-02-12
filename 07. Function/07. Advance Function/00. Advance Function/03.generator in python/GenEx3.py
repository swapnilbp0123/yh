#Progaram for demonstrating the need of generator
#GenEx3.py
def kvrrange(StartVal,StopVal):
	while(StartVal<=StopVal):
		yield  StartVal
		StartVal=StartVal+1


#Main Program
r=kvrrange(10,16)  # Function Call--here 'r' is an object <class, 'generator'>
#To get the value from generator-we use next(genator object)
for val in r:
	print(val)