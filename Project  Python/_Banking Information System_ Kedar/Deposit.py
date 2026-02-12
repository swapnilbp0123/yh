#Deposit.py<---Module Name
from BankingExceptions import InvalidDepositAmountError
import pickle
def deposit():
    try:
        print("-"*60)
        print("\t\t\t\tDeposit Money")
        print("-"*60)
        accno=int(input("\tEnter Your Account Number(4-digits): "))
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
                accpin = input("\tEnter Account PIN(4-digits): ")
                foundpin = False
                if record[3]==accpin:
                    foundpin = True
                if foundpin:
                    depositamt = float(input("\tEnter Deposit Amount: "))
                    if depositamt<0:
                        raise InvalidDepositAmountError
                    elif depositamt>0:
                        record[2] += depositamt
                    with open("CustomerDetails.data", "wb") as fp:
                        for record in records:
                            pickle.dump(record, fp)
                    print("\tAmound Deposited Successfully--✔️verified")
                else:
                    print("\t\t🔴🔴🔴 Account PIN Does Not Match Check\n\t\t\t your Account PIN and try again")
                    print("-" * 60)
            else:
                print("\t\t🔴🔴🔴 Account Number Does Not Exist Check\n\t\t\t your Account Number and try again")
                print("-" * 60)
    except ValueError:
        print("-" * 62)
        print("\t🔴🔴🔴 Don't Enter ALNUMs, STRs or Symbols for\n\t\t Account Number and Account PIN--try again")
        print("-" * 62)