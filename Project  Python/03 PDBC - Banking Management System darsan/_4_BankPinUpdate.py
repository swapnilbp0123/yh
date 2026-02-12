import _1_BankExcept as ex
from _10_BankValidations import PIN_validation
import mysql.connector

def PIN_change():
    try:
        ac_no = int(input("\t\t\tEnter AC No: "))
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
        if ac_no not in all_ac_num:
            raise ex.AcNotExistError
        else:
            get_pin = input("\t\t\tEnter Old PIN: ")
            get_pin_que = "select pin from HDFC where acno = %d" % ac_no
            cur_obj.execute(get_pin_que)
            pin_info = cur_obj.fetchone()
            if get_pin == str(pin_info[0]):
                new_PIN = input("\t\t\tEnter New PIN: ")
                PIN_validation(new_PIN)
            else:
                raise ex.WrongPINError

        pin_update_que = "update HDFC set PIN = '%s' where acno = %d" %(new_PIN,ac_no )
        cur_obj.execute(pin_update_que)
        con_obj.commit()
        print("\t\t\tPIN Changed Successfully !!")
    except ValueError:
        print("-" * 60)
        print("\tDon't Enter Alphabets or Special Characters for Account No")
    except ex.AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except ex.WrongPINError:
        print("-" * 60)
        print("\tWrong PIN Input !! Please Enter Valid PIN")
    except ex.PINLengthError:
        print("-" * 60)
        print("\t\t\t\t\tInvalid PIN Number !!\n\t\t PIN must be of 4 Digit Only")
    except ex.InvalidPINError:
        print("-" * 60)
        print("\t\t\tPin Must Be Digit Only !!\n\tDon't Enter Alphabets or Special Symbols for PIN !! ")
    except ex.EasyPINError:
        print("-" * 60)
        print("\t\t\tToo Easy PIN !!\n\t\t PIN must be Hard to Guess !!")
    except ex.ConsecutivePINError:
        print("-" * 60)
        print("\t\t\tToo Easy PIN !!\n\t\tPIN Cannot be Consecutive Numbers\n\t\t PIN must be Hard to Guess !!")
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")