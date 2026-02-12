#BankingValidations.py<---Module name
import pickle
from BankingExceptions import InvalidLengthOfAccountNumberError,AccountNumberAlreadyExistError,SpaceError,InvalidNameError,InvalidCharacterError,InvalidPinError,SamePinError

#Validating Account Number
def valaccno(accno):
    with open("CustomerDetails.data", "rb") as fp:
        records=list()
        while True:
            try:
                records.append(pickle.load(fp))
            except EOFError:
                break
        found=False
        for record in records:
            if (record[0]==accno):
                found=True
                rec=record
                break
        if len(str(accno))!=4:
            raise InvalidLengthOfAccountNumberError
        elif found:
            raise AccountNumberAlreadyExistError

#Validationg Customer Number
def valname(custname):
    if custname.isspace():
        raise SpaceError
    elif len(custname.split())!=2:
        raise InvalidNameError
    else:
        for char in custname.split():
            if not char.isalpha():
                raise InvalidCharacterError

#Validating Account PIN
def valpin(accpin):
    if len(accpin)!=4:
        raise InvalidPinError

#Validating New Account PIN
def valnewpin(oldaccpin,newaccpin):
    if len(newaccpin)!=4:
        raise InvalidPinError
    if oldaccpin==newaccpin:
        raise SamePinError