# Final-Project--Cpmsc
FinTrack - Personal Finance Tracker
Project Overview
FinTrack is a personal finance program made using Python for my CMPSC 131 final project. The purpose of this program is to help users keep track of their money, spending, and budgets.

The program allows users to load transactions from a text file, view their transactions, and add new ones. It can also organize spending into different categories like groceries, rent, dining, and entertainment.

FinTrack can help users see how much money they are spending, check if they are going over their budget, and find refunds that match previous purchases.

This project uses basic Python concepts like variables, loops, functions, lists, dictionaries, classes, recursion, and files.

How to Set Up the Program
Download and install Python 3.
Open VS Code.
Create a folder for the FinTrack project.
Put fintrack.py and transactions.txt in the same folder.
Open fintrack.py in VS Code.
Run the Python program.
The FinTrack menu will appear in the terminal.
Enter a number from 1 to 12 to choose an option.
To run the program from the terminal, type:

python fintrack.py

Transaction File
The program uses a file called transactions.txt.

This file contains information about different transactions, including the date, description, category, and amount.

Example:

01/03/2026,Paycheck,Income,2100.00 01/05/2026,Grocery Mart,Groceries,-86.47 01/07/2026,Apartment Rent,Rent,-950.00

Positive amounts represent income or refunds.

Negative amounts represent money that was spent.

The program reads the file using basic Python string methods.

FinTrack Menu Options
Load Transactions from File
This option allows the user to load transactions from a text file into the program.

View All Transactions
This option displays all the transactions that have been loaded or added by the user.

Add a New Transaction
This option allows the user to enter a new transaction by providing the date, description, category, and amount. The program checks that the amount is a valid number.

Category Summary
This option shows how much money was spent in each category. It also warns the user if they have gone over their budget.

Monthly Spending Matrix
This option displays spending for each category across all 12 months of the year.

Set a Budget Limit
This option allows the user to set or change a monthly spending limit for a category.

Find Refund/Purchase Matches
This option looks for purchases and refunds that have matching amounts using the two-pointer method.

Search for a Transaction by Date
This option allows the user to search for transactions on a specific date using recursive binary search.

Export Report to File
This option creates a text file containing the category summary and monthly spending information.

Save Session
This option saves the current transactions and budget limits so the information can be used again later.

Load Session
This option loads a previously saved session and restores the transactions and budget limits.

Quit
This option closes the program.

Python Concepts Used
This project uses different Python concepts learned in class.

Variables to store information and calculate totals.
If and elif statements to control the menu.
For loops to go through transactions.
While loops to keep the menu running.
Strings to read and display transaction information.
Lists to store transactions.
Dictionaries to organize spending and budgets.
Two-dimensional lists to organize monthly spending.
Functions to separate different parts of the program.
Recursion to search for transactions by date.
Classes to organize transactions and budget information.
File handling to load, save, and export information.
The two-pointer method to find matching refunds.
Known Issues and Limitations
FinTrack is a basic personal finance program, so it has some limitations.

The program only runs in the terminal.
It does not have a graphical interface.
It does not connect to real bank accounts.
Transactions must be entered manually or loaded from a file.
The transaction file must follow the correct format.
The program only works with the information provided by the user.
Refund matching is based on matching amounts, so it may not always find the correct purchase.
The monthly spending matrix uses the 12 months of the year.
The program does not include advanced security features.
Project Files
fintrack.py The main Python file containing the program.

transactions.txt The text file containing the sample transaction data.

README.md Explains the project, how to run it, and its features.

JOURNAL.md Contains dated entries about problems, testing, and changes made while working on the project.

Demo Screenshots Screenshots showing the different features of the program working correctly.

Conclusion
The goal of FinTrack is to create a simple program that helps users manage their money and understand their spending.

This project also helps demonstrate the Python concepts learned throughout CMPSC 131 by using them to build a working personal finance application.
