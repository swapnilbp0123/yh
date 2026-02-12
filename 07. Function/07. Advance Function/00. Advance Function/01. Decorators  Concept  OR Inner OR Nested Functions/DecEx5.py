#Program for accepting a Line of Text and convert it into Upper and Lower Case by using Decorator
#DecEx5.py
def kvrlower(CT):
	def conversion():
		line,uc=CT()
		lc=line.lower()
		return line,uc,lc
	return conversion

def kvrupper(GL):
	def convertion():
		line=GL()
		uc=line.upper()
		return line,uc
	return convertion

@kvrlower  # here kvrlower is called decorator---kvrlower(kvrupper(getline))
@kvrupper  # here kvrupper is called decorator---kvrupper(getline)
def getline():
	return input("Enter a Line of Text:")

#Main Program
line,uc,lc=getline()
print("Given Line=",line)
print("Upper Case=",uc)
print("Lower Case=",lc)
