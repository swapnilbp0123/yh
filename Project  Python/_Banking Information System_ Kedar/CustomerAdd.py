#CustomerAdd.py
import pickle
from BankingValidations import valaccno,valname,valpin

def addcustomer():
    print("-" * 60)
    print("\t\t\t\tAdd New Customer")
    print("-" * 60)
    try:
        with open("CustomerDetails.data", "ab") as fp:
            accno = int(input("\tEnter New Account Number(4-digits): "))
            valaccno(accno)     #Function Call for Validating Account Number
            custname = input("\tEnter Customer Name: ")
            valname(custname)   #Function Call for Validating Customer Number
            bal = float(1000)
            accpin = input("\tEnter Account PIN(4-digits): ")
            valpin(accpin)      #Function Call for Validating Account PIN
            record=list()
            record.append(accno)
            record.append(custname)
            record.append(bal)
            record.append(accpin)
            pickle.dump(record,fp)
            print("-"*60)
            print("\tNew Account Created Successfully--✔️verified")
            print("-" * 60)
    except ValueError:
        print("-" * 60)
        print("\t🔴🔴🔴 Don't Enter ALNUMs, STRs or Symbols for\n\t\t Account Number and Account PIN--try again")
        print("-" * 60)
