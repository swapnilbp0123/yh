from Banking_3_Menu import menu
from Banking_4_AddCust import add_customer
from Banking_5_Delete import delete_account
from Banking_6_Transactions import withdraw,diposit
from Banking_7_View import view_ac_detail,view_all_ac_details
from Banking_8_UpdatePIN import update_pin
from Banking_9_Search import validate_ac
 
# pycharm madhe run kara (extention download kel nahi vscode madhe )
# vscode  all language sathi use karatat but Pycharm only python sathi ahe
while True:
    try:
        menu()
        choice = int(input("\t\t\tEnter your choice of operation: "))
        match choice:
            case 1:
                add_customer()
            case 2:
                delete_account()
            case 3:
                withdraw()
            case 4:
                diposit()
            case 5:
                view_ac_detail()
            case 6:
                view_all_ac_details()
            case 7:
                validate_ac()
            case 8:
                update_pin()
            case 9:
                print("-"*65)
                print("\t\t\tThanks for using Banking Information System !!")
                print("-"*65)
                break
            case _:
                print("-" * 65)
                print("\t\t\tInvalid choice of operation !! Try again !!")
                print("-" * 65)
    except ValueError:
        print("-" * 65)
        print("\t\t\tInvalid choice of operation !! Try again !!")
        print("-" * 65)
    except :
        print("-" * 60)
        print("\t\tOopss... Something Went Wrong")