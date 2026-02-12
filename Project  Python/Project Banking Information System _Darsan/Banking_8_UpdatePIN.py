import pickle
from Banking_1_Exceptions import AcNotExistError,WrongPINError
from Banking_2_Validations import PIN_validation
from Banking_1_Exceptions import ConsecutivePINError,EasyPINError,PINLengthError,InvalidPINError

def update_pin():
    try:
        with open("Account.data", "rb") as file:
            all_ac_info = list()
            while True:
                try:
                    all_ac_info.append(pickle.load(file))
                except EOFError:
                    break

        ac_no = int(input("\tEnter Account No: "))
        found = False
        for index in range(len(all_ac_info)):
            if all_ac_info[index][0] == ac_no:
                found = True
                ac_index = index
                break

        if found:
            PIN = input("\tEnter Old PIN: ")
            validate = False
            if all_ac_info[index][3] == PIN:
                validate = True
        else:
            raise AcNotExistError

        if validate:
            try:
                new_PIN = input("\tEnter New PIN: ")
            except ValueError:
                print("-" * 60)
                print("\tDon't Enter Alphabets or Special Characters for Account No")
            PIN_validation(PIN)
            all_ac_info[ac_index][3] = new_PIN
            with open("Account.data", "wb") as fp:
                for ac_info in all_ac_info:
                    pickle.dump(ac_info, fp)
            print("\tPIN Updated Successfully !!")
        else:
            raise WrongPINError

    except ValueError:
        print("-" * 60)
        print("\tDon't Enter Alphabets or Special Characters for Account No")
    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")
    except AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except WrongPINError:
        print("-" * 60)
        print("\tWrong PIN Input !! Please Enter Valid PIN")
    except PINLengthError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid PIN Number !!\n\t\t PIN must be of 4 Digit Only")
    except InvalidPINError:
        print("-" * 60)
        print("\t\t\tPin Must Be Digit Only !!\n\tDon't Enter Alphabets or Special Symbols for PIN !! ")
    except EasyPINError:
        print("-" * 60)
        print("\t\t\tToo Easy PIN !!\n\t\t PIN must be Hard to Guess !!")
    except ConsecutivePINError:
        print("-" * 60)
        print("\t\t\tToo Easy PIN !!\n\t\tPIN Cannot be Consecutive Numbers\n\t\t PIN must be Hard to Guess !!")
    except:
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")