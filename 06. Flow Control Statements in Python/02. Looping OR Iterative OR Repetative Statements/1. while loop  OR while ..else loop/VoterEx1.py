#program for Deciding whether Citizens is Eligible to Vote or Not
#VoterEx1.py
while(True):
    age=int(input("Enter UR Age:"))
    if(age>=18):
        print("\t{} Years Citizen is Eligible to Vote".format(age))
        break
    else:
        print("\t{} Years Citizen is Not Eligible to Vote".format(age))