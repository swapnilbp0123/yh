import pickle
from Banking_1_Exceptions import InvalidDepAmtError,InvalidWitAmtError,InsufficientFundError,WrongPINError,AcNotExistError

def withdraw():
    try:
        with open("Account.data", "rb") as fp:
            all_accounts_info = list()
            while True:
                try:
                    ac_info = pickle.load(fp)
                    all_accounts_info.append(ac_info)
                except EOFError:
                    break
    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")

    try:
        ac_no = int(input("\tEnter Account No :"))

        found = False
        for index in range(len(all_accounts_info)):
            if all_accounts_info[index][0] == ac_no:
                found = True
                ac_index = index
                break

        if found:
            try:
                with_amt = float(input("\tEnter Withdraw Amount :"))
                if with_amt < 0:
                    raise InvalidWitAmtError
                elif with_amt+500 > all_accounts_info[ac_index][2]:
                    raise InsufficientFundError
                else:
                    PIN = input("\tEnter Your PIN: ")
                    validate = False
                    if all_accounts_info[ac_index][3] == PIN:
                        validate = True

                if validate:
                    all_accounts_info[ac_index][2] = all_accounts_info[ac_index][2] - with_amt
                    with open("Account.data", "wb") as fp:
                        for info in all_accounts_info:
                            pickle.dump(info, fp)
                        print(f"\tRs {with_amt} Withdrawn Successfully !!")

                else:
                    raise WrongPINError

            except ValueError:
                print("\tDon't Enter Alphabets or Special Characters for Withdrawal Amount")
            except InvalidWitAmtError:
                print("\tInvalid Withdrawal Amount")
            except InsufficientFundError:
                print("\tAccount Balance Insufficient for This Withdrawal Amount")
            except WrongPINError:
                print("\tWrong PIN Input !! Please Enter Valid PIN")
            except:
                print("-" * 60)
                print("\t\tOopss... Something Went Wrong")

        else:
            raise AcNotExistError

    except ValueError:
        print("\tDon't Enter Alphabets or Special Characters for Account No")
    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")
    except AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except:
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")


def diposit():
    try:
        with open("Account.data", "rb") as fp:
            all_accounts_info = list()
            while True:
                try:
                    ac_info = pickle.load(fp)
                    all_accounts_info.append(ac_info)
                except EOFError:
                    break

        ac_no = int(input("\tEnter Account No :"))

        found = False
        for index in range(len(all_accounts_info)):
            if all_accounts_info[index][0] == ac_no:
                found = True
                ac_index = index
                break

        if found:
            try:
                dipo_amt = float(input("\tEnter Deposit Amount :"))
                if dipo_amt < 0:
                    raise InvalidDepAmtError
                else:
                    all_accounts_info[ac_index][2] = all_accounts_info[ac_index][2]+dipo_amt

                with open("Account.data", "wb") as fp:
                    for info in all_accounts_info:
                        pickle.dump(info, fp)
                    print(f"Rs {dipo_amt} Deposited Successfully !!")

            except ValueError:
                print("-" * 60)
                print("\tDon't Enter Alphabets or Special Characters for Deposit Amount")
            except InvalidWitAmtError:
                print("-" * 60)
                print("\tInvalid Withdrawal Amount")
            except:
                print("-" * 60)
                print("\t\tOopss... Something Went Wrong")

        else:
            raise AcNotExistError

    except ValueError:
        print("-" * 60)
        print("\tDon't Enter Alphabets or Special Characters for Account No")
    except FileNotFoundError:
        print("-" * 60)
        print("\tSource File Not Found !!")
    except AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except:
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")