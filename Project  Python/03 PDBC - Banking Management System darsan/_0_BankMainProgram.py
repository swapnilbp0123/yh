from _2_BankMenu import Bank_Menu
from _3_BankAccountOpen import add_customer
from _4_BankPinUpdate import PIN_change
from _5_BankDeposit import deposit
from _6_BankWithDraw import withdraw
from _7_BankSearchCustomer import search_customer
from _8_BankViewCustomers import view_customer,view_all_customers
from _9_BankCloseAccount import del_customer

while True:
    try:
        Bank_Menu()
        choice = input("\t\t\tEnter your choice of operation: ")
        choice = int(choice)
        print("="*80)
        match choice:
            case 1:
                add_customer()
            case 2:
                PIN_change()
            case 3:
                deposit()
            case 4:
                withdraw()
            case 5:
                search_customer()
            case 6:
                view_customer()
            case 7:
                view_all_customers()
            case 8:
                del_customer()
            case 9:
                print("=" * 80)
                print("\t\t\tThanks for using Banking Information System !!")
                print("=" * 80)
                break
            case _:
                print("="*80)
                print("\t\t\tInvalid choice of operation !! Try again !!")
                print("="*80)
    except ValueError:
        print("="*80)
        print("\t\t\tInvalid choice of operation !! Try again !!")
        print("="*80)
    except Exception as e:
        print("-" * 60)
        print(f"\t\t\tOopss... Something Went Wrong\n{e}")