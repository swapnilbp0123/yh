#Program for Demonstrating the Need of Local and Global Variable
#GlobalLocalVarEx2.py
lang="PYTHON"  # here lang is Called Global Variable
def learnAI():
	sub1="AI" # Here sub1 is Local Var
	print("To Learn '{}' Based Applications, we use '{}' Language".format(sub1,lang))
def learnML():
	sub2="ML"  # Here sub2 is Local Var
	print("To Learn '{}' Based Applications, we use '{}' Language".format(sub2,lang))

#Main Program
learnAI() # Function Calls
learnML() # Function Calls