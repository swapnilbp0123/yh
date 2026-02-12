#Program for Extracting the names and mails from given Text where It is Present in File (mails.data)
#ExtractNamesMailsWithFilesEx.py
import re
try:
	with open("C:\\Users\\Swapnil Pawar\\Documents\\Python Naresh It\\16 Regular Expressions in Python\\4 Additional Programs on Regular Expressions\\mails.data","r") as fp:
		filedata=fp.read()
		nsp="[A-Z][a-z]+"
		msp=r"\S+@\S+"
		nameslist=re.findall(nsp,filedata)
		mailslist=re.findall(msp,filedata)
		print("-"*50)
		print("\tNames\t\tMail-IDs")
		print("-"*50)
		for names,mails in zip(nameslist,mailslist):
			print("\t{}\t\t{}".format(names,mails))
		print("-"*50)
except FileNotFoundError:
	print("File does not exist")
