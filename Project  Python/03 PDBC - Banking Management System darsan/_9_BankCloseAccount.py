import mysql.connector
import _1_BankExcept as ex

def del_customer():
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
            get_pin = input("\t\t\tEnter Your PIN: ")
            get_pin_que = "select pin from HDFC where acno = %d" % ac_no
            cur_obj.execute(get_pin_que)
            pin_info = cur_obj.fetchone()
            if get_pin == str(pin_info[0]):
                del_que = "delete from HDFC where acno = %d" % ac_no
                cur_obj.execute(del_que)
                con_obj.commit()
                print("\t\t\tAccount Deleted Successfully !!")
            else:
                raise ex.WrongPINError
    except ValueError:
        print("=" * 80)
        print("\t\t\tDont Enter Alphabets or Special Symbols for Account No, Initial Balance & PIN")
    except mysql.connector.DatabaseError as dbe:
        print("=" * 80)
        print("\t\t\tOpps Something Went Wrong In Database:",dbe)
    except ex.AcNotExistError:
        print("=" * 80)
        print("\t\t\tAccount Not Found !! Invalid Account Number !!")
    except ex.WrongPINError:
        print("-" * 60)
        print("\tWrong PIN Input !! Please Enter Valid PIN")
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")