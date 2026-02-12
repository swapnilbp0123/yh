import mysql.connector
import _1_BankExcept as ex

def search_customer():
    try:
        ac_no = int(input("\t\t\tEnter AC No: "))
        con_obj = mysql.connector.connect(host='127.0.0.1',
                                          user='root',
                                          password='Tiger',
                                          use_pure=True,
                                          database='Banking')
        cur_obj = con_obj.cursor()
        view_que = "select ACNO from HDFC"
        cur_obj.execute(view_que)
        print("=" * 80)
        all_ac_no = [val[0] for val in cur_obj.fetchall()]
        if ac_no in all_ac_no:
            print("="*80)
            print(f"\t\t\tCustomer with Ac. No.: {ac_no} have account in bank !!")
        else:
            raise ex.AcNotExistError
    except ValueError:
        print("=" * 80)
        print("\t\t\tDon't Enter Alphabets or Special Characters for Withdrawal Amount")
    except mysql.connector.DatabaseError as err:
        print("=" * 80)
        print("\t\t\tOpps Something Went Wrong in Database",err)
    except ex.AcNotExistError:
        print("=" * 80)
        print("\t\t\tAccount Not Found !! Invalid Account Number !!")
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")