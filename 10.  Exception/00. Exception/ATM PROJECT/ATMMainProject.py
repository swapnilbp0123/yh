#ATMMainProject.py<--Main Program
from ATMExcept import DepositError, WithDrawError, InSuffFundError
from ATMMenu import menu
from ATMOperations import deposit,withdraw,balenq
while(True):
    try:
        menu()
        ch=int(input("Enter your choice: "))
        match(ch):
            case 1:
                try:
                    deposit()
                except DepositError:
                    print("\tDon't try to deposit -ve / zero value-try again")
                except ValueError:
                    print("\tDon't try to deposit alnums,strs and symbols-try again")
            case 2:
                try:
                    withdraw()
                except WithDrawError:
                    print("\tDon't try to withdraw -ve / zero value-try again")
                except InSuffFundError:
                    print("\tUr Account does not have enough funds to withdraw-read python notes")
                except ValueError:
                    print("\tDon't try to withdraw alnums,strs and symbols-try again")
            case 3:
                balenq()
            case 4:
                print("\tThx for Using Project")
                break
            case _:
                print("\tUR Selection of Operation is wrong-try again")
    except ValueError:
        print("\tDont enter alnunms,strs and symbols for choice-try again")
    except EOFError:
        print("\tDon't Press Unnessary Keys-go for training for Bank Operations")