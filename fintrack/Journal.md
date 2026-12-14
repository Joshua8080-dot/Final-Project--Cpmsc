Milestone 1
Journal Entry 1 - December 3, 2026
Problem: When I chose option 2 to view the transactions, the transactions did not show up.

What I tried: I looked at the menu options and checked how the program loads transactions. I found out that the transaction list starts empty.

What I learned: I need to choose option 1 and load the data file before option 2 can show the transactions.

How I fixed it: I learned to enter transactions.txt using option 1 before choosing option 2.

Journal Entry 2 - December 4, 2026
Problem: I was confused about where the sample transactions were supposed to go.

What I tried: I checked how Python reads files and how the project files should be set up.

What I learned: The sample transactions belong in a separate file called transactions.txt, not inside the Python code. The text file needs to be in the right folder so the program can find it.

How I fixed it: I learned to create transactions.txt in the same folder as fintrack.py and paste the sample data into it. 

Milestone 2

 Journal Entry 3 - December 10, 2026

Problem:** I needed to figure out how to show the total spending for each category and check if it went over a monthly budget.

What I tried: I worked with a dictionary to keep track of the amounts for categories like Groceries and Rent. I also used the monthly spending matrix to compare each month's total with the budget limit.

**What I learned:** Dictionaries can store totals using the category name as the key. I also learned that I have to check each month separately because the budget limits are monthly.

How I fixed it: I used 'category_totals()` to add the amounts for each category and `print_category_summary()` to show an OVER BUDGET warning when a month's spending is too high.

Journal Entry 4 - December 11, 2026

Problem:** I needed the date search to find every transaction on the same date, not just one transaction.

What I tried:** I sorted the transactions by date and used recursive binary search to find a matching date. Then I checked the transactions next to that match.

What I learned:** Binary search can find one matching transaction quickly, but there can be more than one transaction on the same day.

How I fixed it:** I used the recursive search to find a match, then checked to the left and right to collect all transactions with that date. The sample data has two transactions on 01/22/2026 that I can use to test this.


 Milestone 3

 Journal Entry 5 - December 13, 2026

Problem: I needed to find purchases and refunds with matching amounts without checking every possible pair.

What I tried: I worked on sorting the transactions by amount and using a pointer at each end of the list. I compared the two amounts to see if they added up to zero.

What I learned: The two-pointer method can find possible matches without using a nested loop. A negative amount is a purchase, and a positive amount can be a refund.

How I fixed it:** I used `find_refund_matches()` to move the pointers based on the total of the two amounts. I can test it with the Shoe Store pair for $64.99 and the Textbook Store pair for $120.00.

Journal Entry 6 - December 14, 2026

Problem: I needed the program to save transactions and budget limits so they would not disappear when I closed it.

What I tried: I worked on writing the transactions and budgets into a text file. I also added a way to read that file and restore the information. For the report, I used file writing to save the category summary and monthly matrix.

What I learned: Saving and loading are different steps. The program needs to write the information in a format that it can read again later.

How I fixed it: I used `save_session()` and `load_session()` with separate TRANSACTIONS and BUDGETS sections. I also used `export_report()` to create a text report. I can test the saved session by restarting the program and loading `session.txt`.