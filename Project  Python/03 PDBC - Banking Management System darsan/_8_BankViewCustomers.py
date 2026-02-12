import mysql.connector
import _1_BankExcept as ex

def view_customer():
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
                view_que = "select ACNO, CNAME, BALANCE, BNAME from HDFC where ACNO = %d" % ac_no
                cur_obj.execute(view_que)
                cus_data = cur_obj.fetchone()
                print("=" * 80)
                print("\t\t\tAccount Data:")
                print("=" * 80)
                print(f"\t\t\tAc.No: {cus_data[0]}\n\t\t\tCustomer Name: {cus_data[1]}\n\t\t\tBalance: {cus_data[2]}\n\t\t\tBank Name: {cus_data[3]}")
                print("=" * 80)
            else:
                raise ex.WrongPINError
    except ValueError:
        print("=" * 80)
        print("\t\t\tDont Enter Alphabets or Special Symbols for Account No, Initial Balance & PIN")
    except mysql.connector.DatabaseError as dbe:
        print("=" * 80)
        print("\t\t\tOpps Something Went Wrong In Database:",dbe)
    except ex.AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except ex.WrongPINError:
        print("-" * 60)
        print("\tWrong PIN Input !! Please Enter Valid PIN")
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")


def view_all_customers():
    try:
        con_obj = mysql.connector.connect(host='127.0.0.1',
                                          user='root',
                                          password='Tiger',
                                          use_pure=True,
                                          database='Banking')
        cur_obj = con_obj.cursor()
        view_que = "select ACNO, CNAME, BALANCE, BNAME  from HDFC"
        cur_obj.execute(view_que)
        all_cus_data = cur_obj.fetchall()
        col_names = [val[0] for val in cur_obj.description ]
        print("=" * 80)
        print('{0:^15} | {1:^20} | {2:^15} | {3:^15}'.format(col_names[0],col_names[1],col_names[2],col_names[3]))
        print("=" * 80)
        if len(all_cus_data) == 0:
            print("\t\t\t\t\t\tNo Customers Found !!")
            print("=" * 80)
        else:
            for ac_info in all_cus_data:
                print('{0:^15} | {1:^20} | {2:^15} | {3:^15}'.format(ac_info[0], ac_info[1],ac_info[2],ac_info[3]))
            print("=" * 80)
    except mysql.connector.DatabaseError as dbe:
        print("=" * 80)
        print("\t\t\tOpps Something Went Wrong In Database:",dbe)
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")