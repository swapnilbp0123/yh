#UpdatePIN.py<---Module Name
import pickle
from BankingValidations import valnewpin

def pinupdate():
    print("-" * 60)
    print("\t\t\t\tUpdate Account PIN")
    print("-" * 60)
    try:
        accno = int(input("\tEnter Your Account Number(4-digits): "))
        with open("CustomerDetails.data", "rb") as fp:
            records = list()
            while True:
                try:
                    records.append(pickle.load(fp))
                except EOFError:
                    break
            foundacc = False
            for record in records:
                if (record[0] == accno):
                    foundacc = True
                    rec = record
                    break
            if foundacc:
                accpin = input("\tEnter Your Account PIN(4-digits): ")
                foundpin = False
                if rec[3]==accpin:
                    foundpin = True
                if foundpin:
                    print("\tYour Old PIN is: {}".format(rec[3]))
                    newaccpin = input("\n\tEnter Your New Account PIN(4-digits): ")
                    valnewpin(accpin,newaccpin)    #Function Call For Validating New Account Number.
                    rec[3] = newaccpin
                    with open("CustomerDetails.data", "wb") as fp:
                        for record in records:
                            pickle.dump(record,fp)
                    print("\n\tAccount PIN Updated Successfully--✔️verified")
                else:
                    print("\t\t🔴🔴🔴 Account PIN Does Not Exist Check\n\t\t\t your Account PIN and try again")
                    print("-" * 60)
            else:
                print("\t\t🔴🔴🔴 Account Number Does Not Exist Check\n\t\t\t your Account Number and try again")
                print("-" * 60)
    except ValueError:
        print("-" * 62)
        print("\t🔴🔴🔴 Don't Enter ALNUMs, STRs or Symbols for\n\t\t Account Number and Account PIN--try again")
        print("-" * 62)
