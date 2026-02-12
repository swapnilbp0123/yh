import pickle
from Banking_1_Exceptions import AcNumberExistError,InvalidAccountNumberError,IsSpaceError,ZeroLengthError,InvalidInputError,LengthExceedError,WrongInitialBalanceError,PINLengthError,EasyPINError,ConsecutivePINError,InvalidPINError

def account_number_validation(ac_no):
    with open ("Account.data","rb") as fp:
        all_ac_info = list()
        while True:
            try:
                ac_info = pickle.load(fp)
                all_ac_info.append(ac_info)
            except EOFError:
                break

    found = False
    for ac_info in all_ac_info:
        if (ac_info[0] == ac_no):
            found = True
            break
    if len(str(ac_no)) != 10:
        raise InvalidAccountNumberError
    elif found:
        raise AcNumberExistError

def name_validation(name):
    if name.isspace():
        raise IsSpaceError
    elif len(name) == 0:
        raise ZeroLengthError
    elif len(name.split()) != 2:
        raise LengthExceedError
    else:
        words = name.split()
        rname = " ".join(words)
        for i in words:
            if i.isalpha():
                pass
            else:
                raise InvalidInputError
    return rname

def initial_balance_validation(initial_balance):
    if initial_balance < 500:
        raise WrongInitialBalanceError

def PIN_validation(PIN):
    lst = list(PIN)
    if len(PIN) != 4:
        raise PINLengthError
    elif not PIN.isdigit():
        raise InvalidPINError
    elif (lst[0] == lst[1] == lst[2] == lst[3]):
        raise EasyPINError
    elif (int(lst[0])+1 == int(lst[1])) and (int(lst[1])+1 == int(lst[2])) and (int(lst[2])+1 == int(lst[3])):
        raise ConsecutivePINError
    elif (int(lst[0]) == int(lst[1])+1) and (int(lst[1])+1 == int(lst[2])+1) and (int(lst[2])+1 == int(lst[3])+1):
        raise ConsecutivePINError