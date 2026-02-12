#Program for Mobile Number Validation
#MobileNumberValidationEx.py
import re
while(True):
    mno=input("Enter UR Mobile Number:")
    if(len(mno)==10):
        res=re.search(r"\d{10}",mno)
        if(res!=None):
            print("\t{} is Valid Mobile Number".format(mno))
            break
        else:
            print("Mobile Should not Contain non-int Values-try again")
    else:
        print("\t{} Invalid  Length Mobile Number  -try again".format(mno))