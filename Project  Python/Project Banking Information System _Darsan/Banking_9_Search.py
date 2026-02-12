import pickle
from Banking_1_Exceptions import AcNotExistError

def validate_ac():
    try:
        with open("Account.data", "rb") as fp:
            all_accounts_info = list()
            while True:
                try:
                    info = pickle.load(fp)
                    all_accounts_info.append(info)
                except EOFError:
                    break
        ac_no = int(input("\tEnter Account No: "))
        found = False
        for index in range(len(all_accounts_info)):
            if all_accounts_info[index][0] == ac_no:
                found = True
                break

        if found:
            print("\tAccount Found !!")
        else:
            raise AcNotExistError

    except AcNotExistError:
        print("\tAccount Not Found !! Invalid Account Number !!")
    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")
    except:
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")