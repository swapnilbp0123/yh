#Program for Demonstrating the Need of Local and Global Variable
#GlobalLocalVarEx4.py
def learnAI():
	sub1="AI" # Here sub1 is Local Var
	print("To Learn '{}' Based Applications, we use '{}' Language".format(sub1,lang))
def learnML():
	sub2="ML"  # Here sub2 is Local Var
	print("To Learn '{}' Based Applications, we use '{}' Language".format(sub2,lang))

#Main Program
#learnAI() # Function Call----we can't access the global variable 'lang' bcoz It is Defined after Its Call
lang="PYTHON"  # here lang is Called Global Variable
learnML() # Function Calls