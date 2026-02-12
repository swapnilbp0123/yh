import mysql.connector
import _1_BankExcept as ex

def deposit():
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
            try:
                amt = float(input("\t\t\tEnter Amount to Deposit: "))
            except ValueError:
                print("-" * 60)
                print("\tDon't Enter Alphabets or Special Characters for Deposit Amount")
            if amt <= 0:
                raise ex.InvalidDepAmtError
            else:
                with_que = f"update HDFC set balance = balance+{amt} where acno = {ac_no}"
                cur_obj.execute(with_que)
                con_obj.commit()
                print("\tAmount Deposited Successfully !!")
    except ValueError:
        print("-" * 60)
        print("\tDon't Enter Alphabets or Special Characters for Deposit Amount")
    except mysql.connector.DatabaseError as err:
        print("=" * 80)
        print("\t\t\tOpps Something Went Wrong In Database:", err)
    except ex.InvalidDepAmtError:
        print("-" * 60)
        print("\tInvalid Deposit Amount")
    except ex.AcNotExistError:
        print("-" * 60)
        print("\tAccount Not Found !! Invalid Account Number !!")
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")