#CustomerSearch.py<---Module Name
import pickle
def searchcustomer():
    print("-" * 60)
    print("\t\t\t\t\tSearch Customer")
    print("-" * 60)
    try:
        accno = int(input("\tEnter Account Number to View Customer: "))
        print("-" * 60)
        with open("CustomerDetails.data", "rb") as fp:
            records = list()
            while True:
                try:
                    records.append(pickle.load(fp))
                except EOFError:
                    break
            found = False
            for record in records:
                if record[0] == accno:
                    found = True
                    rec = record
                    break
            if found:
                print("\tAccount Number Exist, Valid Customer--✔️verified")
                print("-" * 60)
            else:
                print("\t🔴🔴🔴 Account Number Does Not Exist,\n\t\t\t\t Invalid Customer")
                print("-" * 60)
    except ValueError:
        print("\t\t🔴🔴🔴 Don't Enter ALNUMs, STRs or Symbols for\n\t\t\t\t Account Number--try again")
        print("-" * 60)