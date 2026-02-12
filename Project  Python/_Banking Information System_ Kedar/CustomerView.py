#CustomerView.py<---Module Name
import pickle

def viewcustomer():
    print("-"*60)
    print("\t\t\t\t\tCustomer Details")
    print("-"*60)
    try:
        accno = int(input("\tEnter Account Number to View Customer: "))
        print("-"*60)
        with open("CustomerDetails.data","rb") as fp:
            records=list()
            while True:
                try:
                    records.append(pickle.load(fp))
                except EOFError:
                    break
            found=False
            for record in records:
                if record[0]==accno:
                    found=True
                    rec=record
                    break
            if found:
                print("\tAccount Number: {}".format(rec[0]))
                print("\tCustomer Name: \t{}".format(rec[1]))
                print("\tBalance: \t\t{}".format(rec[2]))
                print("\tPIN: \t\t\t{}".format(rec[3]))
                print("-"*60)
            else:
                print("\t\t🔴🔴🔴 Account Number Does Not Exist Check\n\t\t\t your Account Number and try again")
                print("-"*60)
    except ValueError:
        print("\t\t🔴🔴🔴 Don't Enter ALNUMs, STRs or Symbols for\n\t\t\t\t Account Number--try again")


def viweallcusomers():
    print("-"*60)
    print("\t\t\t\tAll Customer Details")
    print("-"*60)
    print("\tAccNo\tCustName\t\t\t\tBal")
    print("-" *60)
    with open("CustomerDetails.data","rb") as fp:
        records=list()
        while True:
            try:
                records.append(pickle.load(fp))
            except EOFError:
                break
        for record in records:
            print("\t{}\t{}\t\t\t{}".format(record[0],record[1],record[2],record[3]))
        print("-"*60)