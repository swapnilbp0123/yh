#BankInfoSysMainProgram.py<---Main Program
from BankMenu import menu
from CustomerAdd import addcustomer
from CustomerDelete import deletecustomer
from Deposit import deposit
from Withdraw import withdraw
from CustomerView import viewcustomer,viweallcusomers
from CustomerSerach import searchcustomer
from UpdatePIN import pinupdate
from BankingExceptions import *

while True:
    try:
        menu()
        ch=int(input("Enter your Choice: "))
        print("-"*60)
        match ch:
            case 1:
                try:
                    addcustomer()
                except AccountNumberAlreadyExistError:
                    print("\t🔴🔴🔴 Account Number Already Exist")
                except InvalidLengthOfAccountNumberError:
                    print("\t🔴🔴🔴 Account Number Should be 4-digits Only")
                except SpaceError:
                    print("\t🔴🔴🔴 Name Should Not be Space Enter Name and\n\t\t\t\t Surname as Name")
                except InvalidNameError:
                    print("\t🔴🔴🔴 Name Should Consist Name and Surname")
                except InvalidCharacterError:
                    print("\t🔴🔴🔴 Name Should Not Consist Digits or\n\t\t\t\t Special Symbols")
                except InvalidPinError:
                    print("\t🔴🔴🔴 Pin Number Should be 4-digits Only")
                except ValueError:
                    print("\t🔴🔴🔴 Don't Enter ALNUMs, STRs and Symbols")
                except:
                    print("\t🔴🔴🔴 Ooops Something Went Wrong...!")
            case 2:
                deletecustomer()
            case 3:
                try:
                    withdraw()
                except InvalidWithdrawAmountError:
                    print("\t🔴🔴🔴 Withdraw Amount Should Not be Zero or Negative")
                except InsufficientFundsError:
                    print("\t🔴🔴🔴 Your Don't have Sufficient Funds to Withdraw")
                except ValueError:
                    print("\t\t🔴🔴🔴 Don't Enter ALNUMs, STRs or\n\t\t\t Symbols for Withdraw Amount")
                except:
                    print("\t🔴🔴🔴 Ooops Something Went Wrong...!")
            case 4:
                try:
                    deposit()
                except InvalidDepositAmountError:
                    print("\t🔴🔴🔴 Deposit Amount Should Not be Zero or Negative")
                except ValueError:
                    print("\t\t🔴🔴🔴 Don't Enter ALNUMs, STRs or\n\t\t\t Symbols for Deposit Amount")
                except:
                    print("\t🔴🔴🔴 Ooops Something Went Wrong...!")
            case 5:
                viewcustomer()
            case 6:
                viweallcusomers()
            case 7:
                searchcustomer()
            case 8:
                try:
                    pinupdate()
                except InvalidPinError:
                    print("\t🔴🔴🔴 Pin Number Should be 4-digits Only")
                except SamePinError:
                    print("\t🔴🔴🔴 New PIN Number Must Not Be Similar to Old PIN")
                except:
                    print("\t🔴🔴🔴 Ooops Something Went Wrong...!")
            case 9:
                print("\tThankyou for Using this Program")
                print("-"*60)
                break
            case _:
                print("\tInvalid Choice--try again")
                print("-"*60)
    except ValueError:
        print("\t\t🔴🔴🔴 Don't Enter ALNUMs, STRs or\n\t\t\t Symbols for Choice--try again")
        print("-"*60)