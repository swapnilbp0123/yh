#ATMOperations.py<---Module Name
from ATMExcept import DepositError,WithDrawError,InSuffFundError
bal=500.00 # Here bal is call global varioable
def deposit():
    damt=float(input("Enter UR Deposit Amount: ")) # Possibility of raising ValueError
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("\tUR Account xxxxxxxxx123 Credited with INR:{}".format(damt))
        print("\tUR Account xxxxxxxxx123  Balance after Deposit INR:{}".format(bal))
def withdraw():
    global bal
    wamt=float(input("Enter UR Withdraw Amount: ")) # Possibility of raising ValueError
    if(wamt<=0):
        raise WithDrawError
    elif((wamt+500)>bal):
        raise InSuffFundError
    else:
        bal=bal-wamt
        print("\tUR Account xxxxxxxxx123 Debited by INR:{}".format(wamt))
        print("\tUR Account xxxxxxxxx123  Balance after Withdraw INR:{}".format(bal))
def balenq():
    print("\tUR Account xxxxxxxxx123  Balance INR:{}".format(bal))