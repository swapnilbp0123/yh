#CustomerDelete.py<---Module Name
import pickle

def deletecustomer():
    print("-" * 60)
    print("\t\t\t\tDelete Customer")
    print("-" * 60)
    try:
        accno = int(input("\tEnter Account Number(4-digits) to Delete Customer: "))
        with open("CustomerDetails.data", "rb") as fp:
            records = list()
            while True:
                try:
                    records.append(pickle.load(fp))
                except EOFError:
                    break
            found = False
            for record in records:
                if (record[0] == accno):
                    found = True
                    rec = record
                    break
            if found:
                    records.remove(rec)
                    with open("CustomerDetails.data", "wb") as fp:
                        for record in records:
                            pickle.dump(record, fp)
                    print("\tCustomer Account Deleted--✔️verified")
            else:
                print("\tAccount Number Does Not Exist")
                print("-" * 60)
    except ValueError:
        print("-" * 62)
        print("\t\t🔴🔴🔴 Don't Enter ALNUMs, STRs or Symbols for\n\t\t\t\t Account Number--try again")
        print("-" * 62)