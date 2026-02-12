import mysql.connector
import _1_BankExcept as ex


def account_number_validation(ac_no):
    con_obj = mysql.connector.connect(host='127.0.0.1',
                                      user='root',
                                      password='Tiger',
                                      use_pure=True,
                                      database='Banking')
    cur_obj = con_obj.cursor()
    ac_sel_que = "select acno from HDFC"
    cur_obj.execute(ac_sel_que)
    all_ac_info = cur_obj.fetchall()
    all_ac_num = [val[0] for val in all_ac_info]
    if ac_no in all_ac_num:
        raise ex.AcNumberExistError
    elif len(str(ac_no)) != 8:
        raise ex.InvalidAccountNumberError

def name_validation(name):
    if name.isspace():
        raise ex.IsSpaceError
    elif len(name) == 0:
        raise ex.ZeroLengthError
    elif len(name.split()) != 2:
        raise ex.LengthExceedError
    else:
        words = name.split()
        rname = " ".join(words)
        for i in words:
            if i.isalpha():
                pass
            else:
                raise ex.InvalidInputError
    return rname

def initial_balance_validation(initial_balance):
    if initial_balance < 500:
        raise ex.WrongInitialBalanceError

def PIN_validation(PIN):
    lst = list(PIN)
    if len(PIN) != 4:
        raise ex.PINLengthError
    elif not PIN.isdigit():
        raise ex.InvalidPINError
    elif (lst[0] == lst[1] == lst[2] == lst[3]):
        raise ex.EasyPINError
    elif (int(lst[0])+1 == int(lst[1])) and (int(lst[1])+1 == int(lst[2])) and (int(lst[2])+1 == int(lst[3])):
        raise ex.ConsecutivePINError
    elif (int(lst[0]) == int(lst[1])+1) and (int(lst[1])+1 == int(lst[2])+1) and (int(lst[2])+1 == int(lst[3])+1):
        raise ex.ConsecutivePINError