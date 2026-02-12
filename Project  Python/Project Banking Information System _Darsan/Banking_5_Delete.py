import pickle
from Banking_1_Exceptions import AcNotExistError,WrongPINError

def delete_account():
    with open("Account.data", "rb") as fp:
        all_accounts_info = []
        try:
            while True:
                ac_info = pickle.load(fp)
                all_accounts_info.append(ac_info)
        except EOFError:
            pass

    try:
        choice = int(input("\tEnter The Account Number To Delete: "))
        found = False
        for ac_info in all_accounts_info:
            if ac_info[0] == choice:
                found = True
                del_ac = ac_info
                break

        if found:
            PIN = input("\tEnter Your PIN :")
            balance = del_ac[2]
            validation = False
            for ac_info in all_accounts_info:
                if ac_info[3] == PIN:
                    validation = True
                    break

            if validation:
                all_accounts_info.remove(del_ac)
                with open("Account.data", "wb") as fp:
                    for info in all_accounts_info:
                        pickle.dump(info, fp)
                    print(f"\tAccount Deleted Successfully !!\nPlease Collect Your Balance of Rs. {balance} from Cashier!!")
            else:
                raise WrongPINError

        else:
            raise AcNotExistError

    except ValueError:
        print("-" * 60)
        print("\tDon't Enter Alphabets or Special Characters for Account Number")
    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")
    except AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except WrongPINError:
        print("-" * 60)
        print("\tWrong PIN Input !! Please Enter Valid PIN")
    except:
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")