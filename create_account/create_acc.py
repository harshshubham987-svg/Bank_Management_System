'''
=========================================================
create_acc.py
=========================================================

Purpose:
This file is responsible for creating a new bank account
by collecting and validating all user details.

It contains the Person class which handles:

1. Personal detail validation
   - Name
   - Age
   - Address
   - Mobile Number
   - PAN Number
   - Aadhaar Number

2. Account creation details
   - Random Account Number Generation
   - Account Type Selection
   - Transaction PIN Setup

3. Final data collection
   - Stores all validated data into a dictionary
   - Returns complete account details

This file acts as the account registration module of the
Bank Management System.
=========================================================
'''

# importing random module for account number generation
import random as rn


# Person class handles all customer related validations
class Person:

    # validate customer name
    def valid_name(self):
        while True:
            name = input("Enter your name :- ").capitalize().strip()

            # name should not be empty and minimum 5 characters
            if len(name) == 0 or len(name) < 5:
                print("please enter your valid name")
            else:
                return name

    # validate customer age
    def valid_age(self):
        while True:
            age = int(input("your Age :- "))

            # minimum age requirement for account opening
            if age < 18:
                print("you are minor! you ar not Eligible")
            else:
                return age

    # validate customer address
    def valid_address(self):
        while True:
            address = input("Your full address :- ").title()

            # address should contain proper details
            if len(address) == 0 or len(address) < 10:
                print("please Enter your full address as pe addhar details")

            else:
                return address

    # validate mobile number
    def valid_mobile(self):
        while True:
            mob = int(input("Enter Mobile No. :- "))

            # checking mobile number length
            if not isinstance(mob, int) and len(mob) < 10:
                print("please Enter the valid 10 digit mobile number")
            else:
                return mob

    # validate PAN card number
    def valid_pan(self):
        while True:
            pan = input("PAN no. in capital :- ").upper()

            # PAN must be alphanumeric and exactly 10 characters
            if not pan.isalnum() or len(pan) < 10 or len(pan) > 10:
                print("please enter the valid PAN number!")
            else:
                return pan

    # validate Aadhaar number
    def valid_addhar(self):
        while True:
            addh = int(input("Addhaar Number:- "))

            # Aadhaar must be exactly 12 digits
            if len(str(addh)) < 12 or len(str(addh)) > 12:
                print("Please Enter the valid 12 digit Addhaar number!")
            else:
                return addh

    # generate random 12 digit account number
    def generate_acc_no(self):

        # possible digits for account number
        num = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

        acc_no = 0

        # generating 12 random digits
        for i in range(12):
            n = rn.choice(num)
            acc_no = (acc_no * 10) + n

        return acc_no

    # validate account type
    def valid_type(self):
        while True:
            typ = input("Enter Account Type : (Saving / Current) :- ").capitalize()

            # only Saving or Current account allowed
            if typ != "Saving" and typ != "Current":
                print("Please Enter the valid Type :- (Saving / Current)")
            else:
                return typ + " Account"

    # validate transaction pin
    def valid_pin(self):
        while True:
            t_pin = int(input("Transction Pin (t_pin) 4 digit :- "))
            r_tpin = int(input(" Confirm-Transction Pin (t_pin) 4 digit :- "))

            # pin must be 4 digit and both entries should match
            if len(str(t_pin)) == 4 and t_pin == r_tpin:
                return t_pin
            else:
                print("please aenter the valid 4 digit pin and both pin should be same.")

    # collect all person details and store in dictionary
    def person_details(self):

        # dictionary for storing complete customer data
        dic = {}

        # storing validated name
        name = self.valid_name()
        dic["name"] = name

        # storing validated age
        age = self.valid_age()
        dic["Age"] = age

        # storing validated address
        address = self.valid_address()
        dic["Address"] = address

        # storing validated mobile number
        mobile = self.valid_mobile()
        dic["mobile"] = mobile

        # storing validated PAN
        pan = self.valid_pan()
        dic["Pan"] = pan

        # storing validated Aadhaar
        addhar = self.valid_addhar()
        dic["Addhaar"] = addhar

        # generating account number
        acc = self.generate_acc_no()
        dic["Account No"] = acc

        # storing account type
        acc_type = self.valid_type()
        dic["Account Type"] = acc_type

        # default opening balance
        dic["Balance"] = 1000

        # storing transaction pin
        t_pin = self.valid_pin()
        dic["T_pin"] = t_pin

        # returning final customer data
        return dic