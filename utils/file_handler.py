'''
=========================================================
file_handler.py
=========================================================

Purpose:
This file handles all JSON file operations in the
Bank Management System.

It contains utility functions for:

1. Loading data from JSON files
2. Saving data into JSON files
3. Creating a file automatically if it does not exist

Why this file is important:
- It acts like a mini database handler
- Stores account details permanently
- Stores transaction history
- Helps retrieve saved records whenever needed

This module makes data persistent even after program closes.
=========================================================
'''

# importing required modules
import json
import os


# function to load data from json file
def load_json(file_name):

    # check if file exists
    if not os.path.exists(file_name):

        # if file does not exist, create empty json file
        with open(file_name, "w") as file:
            json.dump([], file)

    # open file in read mode and load data
    with open(file_name, "r") as file:
        return json.load(file)


# function to save data into json file
def save_json(file_name, data):

    # open file in write mode and save updated data
    with open(file_name, "w") as file:

        # indent=4 makes json readable (pretty format)
        json.dump(data, file, indent=4)