'''
=========================================================
withdraw.py
=========================================================

Purpose:
This file handles the withdrawal functionality of the
Bank Management System.

It contains the Withdraw class which is responsible for:

1. Taking withdrawal amount from the user
2. Validating withdrawal amount
3. Checking sufficient account balance
4. Deducting amount from current balance
5. Creating transaction history record
   (Date, Time, Account Number, Withdraw Amount)

Rules:
- Minimum withdrawal amount must be 500
- Withdrawal amount cannot exceed current balance

This module helps in secure money withdrawal and keeps
transaction details for future bank statements.
=========================================================
'''

# importing date and time module for transaction record
from datetime import datetime, date


# Withdraw class handles all withdrawal related operations
class Withdraw:

    # constructor initializes current balance and account number
    def __init__(self, balnc, acc):
        self.balnc = balnc
        self.acc = acc

    # validate withdrawal amount
    def valid_amt(self):
        while True:
            amt = int(input("Withdraw Ammount :- "))

            # check if amount is valid and within available balance
            if amt >= 500 and isinstance(amt, int) and amt <= self.balnc:
                return amt

            # insufficient balance case
            elif amt > self.balnc:
                print("InSufficient Balance !")

            # invalid amount case
            else:
                print("please Enter the valid amount more than o equal to 500")

    # perform withdrawal operation
    def withdra(self):

        # get validated withdrawal amount
        amt = self.valid_amt()

        # dictionary to store transaction details
        dic = {}

        # storing transaction date
        dic["Date"] = date.today().strftime("%d-%m-%Y")

        # storing account number
        dic["Account No"] = self.acc

        # storing withdrawn amount
        dic["Withdraw Amount"] = amt

        # storing transaction time
        dic["Time"] = datetime.now().strftime("%H:%M:%S")

        # calculating remaining balance after withdrawal
        cur_balnc = self.balnc - amt

        # return updated balance and transaction record
        return (cur_balnc, dic)