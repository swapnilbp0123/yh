import pickle
from Banking_1_Exceptions import AcNotExistError

def view_ac_detail():
    try:
        choice = int(input("\tEnter Account Number To View Details: "))
        with open ("Account.data","rb") as fp:
            all_ac_info = list()
            while True:
                try:
                    ac_info = pickle.load(fp)
                    all_ac_info.append(ac_info)
                except EOFError:
                    break

        found = False
        for index in range(len(all_ac_info)):
            if all_ac_info[index][0] == choice:
                found = True
                ac_index = index
                break

        if found:
            print("\tAccount Number : ", all_ac_info[ac_index][0])
            print("\tAccount Holder Name : ", all_ac_info[ac_index][1])
            print("\tAccount Balance : ", all_ac_info[ac_index][2])
        else:
            raise AcNotExistError

    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")
    except ValueError:
        print("-" * 60)
        print("\tDont Enter Alphabets or Special Symbols for Account No !!")
    except AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except:
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")

def view_all_ac_details():

    try:
        with open ("Account.data","rb") as fp:
            all_ac_info = list()
            while True:
                try:
                    ac_info = pickle.load(fp)
                    all_ac_info.append(ac_info)
                except EOFError:
                    break

        print("-" * 60)
        print("\t\t\t\tAll Account Details")
        print("-" * 60)
        print('{0:^15} | {1:^20} | {2:^15}'.format('Account Number','Account Holder Name','Account Balance'))
        print("-" * 60)
        for ac_info in all_ac_info:
            print('{0:^15} | {1:^20} | {2:>15}'.format(ac_info[0], ac_info[1],ac_info[2]))
        print("-"*60)

    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")