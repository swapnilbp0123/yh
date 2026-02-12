import mysql.connector
import _10_BankValidations as val
import _1_BankExcept as ex

def add_customer():
    try:
        ac_number = int(input("\t\t\tEnter Account Number (08 Digits) : "))
        val.account_number_validation(ac_number)
        ac_holder = input("\t\t\tEnter Account Holder Name (First Name & Last Name Only) : ")
        ac_holder =  val.name_validation(ac_holder)
        initial_balance = float(input("\t\t\tEnter Initial Balance (Minimum Balance Must be 500): "))
        val.initial_balance_validation(initial_balance)
        PIN = input("\t\t\tEnter PIN Number (Enter Strong PIN): ")
        val.PIN_validation(PIN)
        bank_name = input("\t\t\tEnter Bank Name: ")

        con_obj = mysql.connector.connect(host='127.0.0.1',
                                          user='root',
                                          password='Tiger',
                                          use_pure=True,
                                          database='Banking')
        cur_obj = con_obj.cursor()
        add_que = "insert into HDFC values (%d,'%s',%f,'%s','%s')" % (ac_number, ac_holder, initial_balance, PIN, bank_name)
        cur_obj.execute(add_que)
        con_obj.commit()
        print("\t\t\tCustomer Added Successfully !!")


    except ValueError:
        print("=" * 80)
        print("\t\t\tDont Enter Alphabets or Special Symbols for Account No, Initial Balance & PIN")
    except mysql.connector.DatabaseError as dbe:
        print("=" * 80)
        print("\t\t\tOpps Something Went Wrong In Database:",dbe)
    except ex.AcNumberExistError:
        print("=" * 80)
        print("\t\t\tAccount Number Already Exist !! \n\t\t\tAccount Number Must Be Unique")
    except ex.InvalidAccountNumberError:
        print("=" * 80)
        print("\t\t\tInvalid Account Number !! \n\tAccount Number Must Be 10 Digit Number Only !!")
    except ex.IsSpaceError:
        print("=" * 80)
        print("\t\t\t\t\tInvalid Name !!\n\t\t\t\tName Cannot be Space !!")
    except ex.ZeroLengthError:
        print("=" * 80)
        print("\t\t\t\t\tInvalid Name !!\n\t\t\t\tName Cannot be Empty !!")
    except ex.LengthExceedError:
        print("=" * 80)
        print("\t\t\t\t\tInvalid Name !!\n\tOnly Enter First & Last Name for Your Account Holder Name !!")
    except ex.InvalidInputError:
        print("=" * 80)
        print("\t\t\t\t\tInvalid Name !!\n\t\t\t\tDon't Enter Digits or Special Symbols for Name !!")
    except ex.WrongInitialBalanceError:
        print("=" * 80)
        print("\t\t\t\t\tInvalid Initial !!\n\t\t Initial Balance Must Be 500 or More !!")
    except ex.PINLengthError:
        print("=" * 80)
        print("\t\t\t\t\tInvalid PIN Number !!\n\t\t PIN must be of 4 Digit Only")
    except ex.InvalidPINError:
        print("=" * 80)
        print("\t\t\tPin Must Be Digit Only !!\n\t\t Don't Enter Alphabets or Special Symbols for PIN !! ")
    except ex.EasyPINError:
        print("=" * 80)
        print("\t\t\tToo Easy PIN !!\n\t\t PIN must be Hard to Guess !!")
    except ex.ConsecutivePINError:
        print("=" * 80)
        print("\t\t\tToo Easy PIN !!\n\t\tPIN Cannot be Consecutive Numbers\n\t\t PIN must be Hard to Guess !!")
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")