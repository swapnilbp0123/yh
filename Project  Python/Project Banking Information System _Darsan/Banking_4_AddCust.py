import pickle

from Banking_2_Validations import account_number_validation,name_validation,initial_balance_validation,PIN_validation
from Banking_1_Exceptions import InvalidAccountNumberError,AcNumberExistError,IsSpaceError,ZeroLengthError,InvalidInputError,LengthExceedError,WrongInitialBalanceError,PINLengthError,EasyPINError,ConsecutivePINError,InvalidPINError

def add_customer():
    try:
        ac_number = int(input("\tEnter Account Number (10 Digits) : "))
        account_number_validation(ac_number)
        ac_holder = input("Enter Account Holder Name (First Name & Last Name) : ")
        ac_holder = name_validation(ac_holder)
        initial_balance = float(input("Enter Initial Balance (Minimum Balance Must be 500): "))
        initial_balance_validation(initial_balance)
        PIN = input("Enter PIN Number (Enter Strong PIN): ")
        PIN_validation(PIN)

        ac_details = list()
        ac_details.append(ac_number)
        ac_details.append(ac_holder)
        ac_details.append(initial_balance)
        ac_details.append(PIN)

        with open("Account.data", "ab") as fp:
            pickle.dump(ac_details, fp)
            print("Account Created Successfully !!")
    except ValueError:
        print("-"*60)
        print("Dont Enter Alphabets or Special Symbols for Account No, Initial Balance & PIN")
    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")
    except InvalidAccountNumberError:
        print("-" * 60)
        print("\t\tInvalid Account Number !! \nAccount Number Must Be 10 Digit Number Only !!")
    except AcNumberExistError:
        print("-" * 60)
        print("\t\tAccount Number Already Exist !! \n\t\tAccount Number Must Be Unique")
    except IsSpaceError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid Name !!\n\t\t\t\tName Cannot be Space !!")
    except ZeroLengthError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid Name !!\n\t\t\t\tName Cannot be Empty !!")
    except InvalidInputError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid Name !!\n\t\t\t\tDon't Enter Digits or Special Symbols for Name !!")
    except LengthExceedError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid Name !!\n\tOnly Enter First & Last Name for Your Account Holder Name !!")
    except WrongInitialBalanceError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid Initial !!\n\t\t Initial Balance Must Be 500 or More !!")
    except PINLengthError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid PIN Number !!\n\t\t PIN must be of 4 Digit Only")
    except EasyPINError:
        print("-" * 60)
        print("\t\t\tToo Easy PIN !!\n\t\t PIN must be Hard to Guess !!")
    except ConsecutivePINError:
        print("-" * 60)
        print("\t\t\tToo Easy PIN !!\n\t\tPIN Cannot be Consecutive Numbers\n\t\t PIN must be Hard to Guess !!")
    except InvalidPINError:
        print("-" * 60)
        print("\t\t\tPin Must Be Digit Only !!\n\t\t Don't Enter Alphabets or Special Symbols for PIN !! ")
    except:
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")
