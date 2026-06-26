'''
=========================================================
Bank_System.py
=========================================================

Purpose:
This is the main banking logic file of the Bank Management
System.

It acts as the core controller that connects all modules.

This file handles:

1. Account Creation
2. Deposit Operations
3. Withdraw Operations
4. Current Balance Checking
5. Transaction History Display

Connected Modules:
- create_acc.py -> for account creation
- deposit.py -> for money deposit
- withdraw.py -> for money withdrawal
- file_handler.py -> for JSON file handling

Database Files:
- person_data.json -> stores account details
- depo_his.json -> stores deposit history
- Withdraw_his.json -> stores withdrawal history

This file is the heart of the entire banking system.
=========================================================
'''

# importing account creation module
from create_account.create_acc import Person

# importing deposit module
from Deposite.deposit import Deposit

# importing json file utility functions
from utils.file_handler import load_json
from utils.file_handler import save_json

# importing date and time for transaction records
from datetime import datetime, date

# importing withdrawal module
from Transaction.withdraw import Withdraw


# Main Bank System Class
class BankSystem:

    # constructor loads all account data
    def __init__(self):
        self.data = load_json("database/person_data.json")

    # create new bank account
    def create_account():

        # creating Person object for collecting user details
        crea = Person()

        # collecting all validated details
        result = crea.person_details()

        # adding new account into database
        self.data.append(result)

        # saving updated account data
        save_json("database/person_data.json", self.data)

        print("Account Created Successfully!")

    # deposit money into account
    def deposit(self):

        # loading deposit history
        depo = load_json("database/depo_his.json")

        # dictionary for storing current deposit transaction
        depo_dic = {}

        # taking account verification inputs
        name = input("Account Holder Name :- ").capitalize()
        account = int(input("Enter Account Number :- "))

        # checking account details
        for dat in self.data:
            if dat["name"] == name and dat["Account No"] == account:

                # getting current balance
                balnc = dat.get("Balance")

                # creating deposit object
                dp = Deposit(balnc)

                # performing deposit
                new_balnc = dp.deposit()

                # checking if deposit successful
                if new_balnc > balnc:

                    # updating balance
                    dat["Balance"] = new_balnc

                    # saving updated account data
                    save_json("database/person_data.json", self.data)

                    # creating deposit transaction record
                    depo_dic["Account No"] = account
                    depo_dic["Amount"] = new_balnc - balnc
                    depo_dic["Date"] = date.today().strftime("%d-%m-%Y")
                    depo_dic["Time"] = datetime.now().strftime("%H:%M:%S")

                    # storing deposit history
                    depo.append(depo_dic)

                    # saving deposit history
                    save_json("database/depo_his.json", depo)

                    return f"amount : {new_balnc - balnc} is Deposit sucessfully"

                else:
                    return "Some things went wrong!"

        else:
            return "No Account Found !"

    # withdraw money from account
    def With_draw(self):

        # loading withdrawal history
        wdra = load_json("database/Withdraw_his.json")

        # taking account verification inputs
        name = input("Account Holder Name :- ").capitalize()
        acc = int(input("Account Number :- "))
        pin = int(input("Transcation Pin :- "))

        # checking account details
        for dat in self.data:
            if dat["name"] == name and dat["Account No"] == acc and dat["T_pin"] == pin:

                # getting current balance
                balnc = dat["Balance"]

                # creating withdrawal object
                w1 = Withdraw(balnc, acc)

                # performing withdrawal
                new_baln, w_data = w1.withdra()

                # checking if withdrawal successful
                if new_baln < balnc:

                    # updating balance
                    dat["Balance"] = new_baln

                    # saving updated account data
                    save_json("database/person_data.json", self.data)

                    # saving withdrawal history
                    wdra.append(w_data)
                    save_json("database/Withdraw_his.json", wdra)

                    return f"Trancation Complete!\n{balnc - new_baln} is successfully Withdraw\n Your Current Balance is {new_baln}."

                else:
                    return ("Transcation Faield!\nSomething wents Wrong!")

        else:
            return ("Transcation Failed!\nIncorrect Details")

    # check current balance
    def current_balance(self):

        # taking account verification inputs
        name = input("Account Holder Name :- ").capitalize().strip()
        acc = int(input("Account Number:- "))
        pin = int(input("Transcation Pin :- "))

        # basic input validation
        if len(name) > 0 and len(str(acc)) == 12 and len(str(pin)) == 4:

            # checking user account
            for dat in self.data:
                if dat["name"] == name and dat["Account No"] == acc and dat["T_pin"] == pin:

                    curr_baln = dat.get("Balance")

                    print("")
                    print("-" * 100)

                    return f"Name : {name}\nAccount_Number : {acc}\nCurrent_Balance : {curr_baln}"

            else:
                return "Invallid Details"

        return "please Enter the valid details!"

    # show complete transaction history
    def show_transcation(self):

        # loading deposit and withdrawal history
        depo = load_json("database/depo_his.json")
        withdra = load_json("database/Withdraw_his.json")

        # taking account verification inputs
        name = input("Account Holder Name :- ").capitalize().strip()
        acc = int(input("Account Number :- "))
        pin = int(input("Transcation Pin :- "))

        found = False

        # validating input details
        if len(name) > 0 and len(str(acc)) == 12 and len(str(pin)) == 4:

            # verifying user account
            for d in self.data:
                if d["name"] == name and d["Account No"] == acc and d["T_pin"] == pin:

                    found = True
                    curr_baln = d["Balance"]

                    print("")
                    print("-" * 100)

                    # printing account details
                    print(f"Name : {name}\nAccount_Number : {acc}\nCurrent_Balance : {curr_baln}")
                    break

            else:
                print("No User Found")

            if found:

                # showing deposit history
                depo_found = False

                print("=" * 100)
                print(" " * 42, "Deposite History", " " * 42)
                print("=" * 100)

                for his in depo:
                    if his["Account No"] == acc:
                        depo_found = True
                        amt = his["Amount"]
                        date = his["Date"]
                        time = his["Time"]

                        print(f"Deposit - Amount :- +{amt}\nDate : {date}\nTime : {time}")
                        print("-" * 20)

                if not depo_found:
                    print("No data Found!")

                # showing withdrawal history
                print("=" * 100)
                print(" " * 42, "Withdraw History", " " * 42)
                print("=" * 100)

                wit_found = False

                for his in withdra:
                    if his["Account No"] == acc:
                        wit_found = True
                        amt = his["Withdraw Amount"]
                        date = his["Date"]
                        time = his["Time"]

                        print(f"Withdrawal - Amount :- -{amt}\nDate : {date}\nTime : {time}")
                        print("-" * 20)

            if not wit_found:
                print("No data Found!")

        else:
            print("Enter the valid details !")