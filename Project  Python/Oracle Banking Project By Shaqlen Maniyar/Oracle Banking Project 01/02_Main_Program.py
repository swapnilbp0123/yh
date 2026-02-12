from Bank_Menu import Menu
from Open_AC import Open_account
from PIN_Generate import Pin_update,generate_pin
from Deposit import Deposit
from Withdraw import Withdraw
from View_All_Cust import Viewall
from Search_Cust import search_cust
from View_Single_cust import view_customer
from Delete_Ac import Delete_Ac

while True:
    Menu()
    ch = int(input("Enter your choice:"))
    print("=" * 50)
    try:
        match(ch):
            case 1 :
                Open_account()
            case 2 :
                generate_pin()
            case 3 :
                Pin_update()
            case 4 :
                Deposit()
            case 5 :
                Withdraw()
            case 6 :
                search_cust()
            case 7 :
                view_customer()
            case 8 :
                Viewall()
            case 9 :
                Delete_Ac()
            case 10 :
                print("Thank You For Using Banking Program...!")
                print("*"*50)
                break
    except ValueError:
        print("Enter a valid choice")