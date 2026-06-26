'''
=========================================================
main.py
=========================================================

Purpose:
This is the starting file (entry point) of the Bank
Management System.

It controls the complete user interaction flow.

Main Responsibilities:

1. Display Main Menu
   - Login
   - Register
   - Exit

2. Authenticate Existing Users

3. Redirect users to banking services:
   - Deposit Money
   - Withdraw Money
   - Check Current Balance
   - View Bank Statement / Transaction History

4. Handle invalid inputs safely using try-except

Flow:
Program Start
    ↓
Main Menu
    ↓
Login / Register
    ↓
Bank Services Menu
    ↓
Perform Banking Operations

This file acts as the user interface controller.
=========================================================
'''

# importing main banking controller
from Bank_System import BankSystem

# importing function to load stored account data
from utils.file_handler import load_json


# banking services menu after successful login
def menu(bank):
    while True:

        # showing available banking options
        print("------Menue-----\n1.Deposite Money\n2.Withdrawl Money\n3.Check Balance\n4.Bank_Statement\n5.exit")

        try:
            # taking user choice
            res = int(input("Enter Your Choice (1,2,3,4,5) :- "))

            # deposit money
            if res == 1:
                print(bank.deposit())

            # withdraw money
            elif res == 2:
                print(bank.With_draw())

            # check current balance
            elif res == 3:
                print(bank.current_balance())

            # show complete transaction history
            elif res == 4:
                bank.show_transcation()

            # exit banking menu
            else:
                return False

        # handling invalid input
        except:
            print("Please Enter the valid option (1, 2, 3, 4) and Enter 5 or any number to exit.")


# main program execution starts here
def main():

    # creating BankSystem object
    bank = BankSystem()

    # loading all registered account data
    data = load_json("database/person_data.json")

    while True:

        # welcome screen
        print("=" * 100)
        print(" " * 40, "Welcome To Apna Bank", " " * 40)
        print("=" * 100)

        # main menu options
        print("Options:-\n1. Login\n2.Register(New User)\n3.Exit")

        try:
            # taking user choice
            res = int(input("choose Option:- (1,2,3) :- "))

            # login option
            if res == 1:

                # taking login credentials
                name = input("Account Holder Name :- ").capitalize().strip()
                acc = int(input("Account Number:- "))
                pin = int(input("4 - Digit Pin :- "))

                # validating basic login details
                if len(name) > 0 and len(str(acc)) == 12 and len(str(pin)) == 4:

                    found = False

                    # checking user account in database
                    for d in data:
                        if d["name"] == name and d["Account No"] == acc and d["T_pin"] == pin:
                            found = True

                            # login successful
                            print("=" * 100)
                            print(" " * 44, f"Welcome {name[:6]}.. sir", " " * 44)
                            print("=" * 100)
                            break

                    else:
                        print("You are not Authorised to Apna Bank. Please Regeister your self..")

                    # redirecting to banking services
                    if found:
                        res = menu(bank)

                        # exiting after user chooses exit
                        if not res:
                            print("-" * 100)
                            print(" " * 45, "Thank You For Visiting", " " * 45)
                            print("-" * 100)
                            break

                else:
                    print("Enter the valid Details!")

            # registration option
            elif res == 2:

                print("=" * 100)
                print(" " * 44, "Registration page", " " * 44)
                print("=" * 100)

                # creating new account
                print(bank.create_account())

                print("-" * 100)

            # exit option
            else:
                print("-" * 100)
                print(" " * 45, "Thank You For Visiting", " " * 45)
                print("-" * 100)
                break

        # handling invalid menu choice
        except:
            print("please enter the valid Option number(1,2,3)")
            print("-" * 100)


# starting the program
if __name__ == "__main__":
    main()