import mysql.connector
import _1_BankExcept as ex

def withdraw():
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

            amt = float(input("\t\t\tEnter Amount to Withdraw: "))

            if amt <= 0:
                raise ex.InvalidWitAmtError
            else:
                get_pin = input("\t\t\tEnter Your PIN: ")
                get_pin_que = "select pin from HDFC where acno = %d" % ac_no
                cur_obj.execute(get_pin_que)
                pin_info = cur_obj.fetchone()
                if get_pin == str(pin_info[0]):
                    get_bal_que = "select balance from HDFC where acno = %d" % ac_no
                    cur_obj.execute(get_bal_que)
                    bal_info = cur_obj.fetchone()
                    if amt+500 > bal_info[0]:
                        raise ex.InsufficientFundError
                    else:
                        with_que = f"update HDFC set balance = balance-{amt} where acno = {ac_no}"
                        cur_obj.execute(with_que)
                        con_obj.commit()
                        print("\t\t\tAmount Withdrawn Successfully !!")
                else:
                    raise ex.WrongPINError
    except ValueError:
        print("=" * 80)
        print("\t\t\tDon't Enter Alphabets or Special Characters for Withdrawal Amount")
    except mysql.connector.Error as err:
        print("="*80)
        print("\t\t\tOpps Something Went Wrong In Database:", err)
    except ex.AcNotExistError:
        print("=" * 80)
        print("\t\t\tAccount Not Found !! Invalid Account Number !!")
    except ex.InvalidWitAmtError:
        print("\t\t\tInvalid Withdrawal Amount")
    except ex.InsufficientFundError:
        print("=" * 80)
        print("\t\t\tAccount Balance Insufficient for This Withdrawal Amount")
    except ex.WrongPINError:
        print("=" * 80)
        print("\t\t\tWrong PIN Input !! Please Enter Valid PIN")
    except Exception as e:
        print("=" * 80)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")