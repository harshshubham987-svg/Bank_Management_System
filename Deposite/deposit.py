'''
=========================================================
deposit.py
=========================================================

Purpose:
This file handles the deposit functionality of the
Bank Management System.

It contains the Deposit class which is responsible for:

1. Taking deposit amount from the user
2. Validating the deposit amount
3. Updating the current account balance
4. Returning the updated balance

Rules:
- Minimum deposit amount must be 500.

This module is used whenever a user wants to add money
to their bank account.
=========================================================
'''


# Deposit class handles all deposit related operations
class Deposit:

    # constructor initializes current account balance
    def __init__(self, balnc):
        self.balnc = balnc

    # validate deposit amount
    def valid_amount(self):
        while True:
            amt = int(input("Enter Deposit Amt. :- "))

            # minimum deposit amount check
            if amt >= 500:
                return amt
            else:
                print("please Enter amount more then or equal to 500.")

    # perform deposit operation
    def deposit(self):

        # get validated deposit amount
        amount = self.valid_amount()

        # add deposited amount into current balance
        self.balnc += amount

        # return updated balance
        return self.balnc