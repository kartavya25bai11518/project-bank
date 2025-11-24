 Children Bank – Python Banking System

This project is a command-line based banking system built using Python.
It allows users to create accounts, log in, check balance, perform transactions, open fixed deposits, apply for loans, and more.
All data is stored in a CSV file (bank_info.csv), making the program simple yet realistic.


---

 Project Overview

This banking system includes:

New user registration

Existing user login

Debit & credit operations

Fixed Deposit creation (Simple Interest)

Personal loan application

FD & loan status checks

Persistent storage using CSV



---

 Files in This Project

File Name	Description

project_bank.py	Main Python program
bank_info.csv	User database file (automatically created/updated)
README.md	Documentation file



---

 How to Run the Program

Make sure Python is installed, then run:

python project_bank.py

Keep bank_info.csv in the same directory (it will be created automatically on first run).


---

 Python Modules Used

random → for generating a 12-digit unique account number

csv → for reading and writing account records



---

 Demo Account for Testing

Use this to quickly test the program:

Field	Value

Username	kartavya
Account Number	715394129614
Balance	₹10,000


If login doesn’t work, create a new account.


---

 Account Creation Requirements

The program validates the following:

Name (not empty)

Address (minimum length 5)

Date of birth (valid DD-MM-YYYY)

Must be 18+ years old

Aadhaar number (12 digits)

PAN card (10 characters)

Phone number (10 digits)

Minimum initial deposit: ₹500


Once registered, the user receives a 12-digit account number.


---

 Main Menu Options

After login, the user can choose:

1. Debit Amount
2. Credit Amount
3. Fixed Deposit (FD)
4. Apply for Loan
5. Check Account Balance
6. Check FD Status
7. Check Loan Status
8. Exit


---

 Banking Features Explained

 Debit Amount

Withdraw money from the account

Validates sufficient balance


 Credit Amount

Deposit money into the account


 Fixed Deposit (FD)

FD options with simple interest:

FD Duration	Interest Rate

1 year	7%
2 years	7.2%
3 years	7.3%
5 years	7.5%


Rules:

Minimum amount: ₹5,00,000

Only one FD allowed per account

Cannot close account before FD maturity


 Loan Application

Only personal loan

Maximum limit: ₹50,00,000

Interest rate: 8.7%

Must repay entire amount at once

Failure to repay → Bankrupt (as per program message)


 Check Balance

Displays current balance.

 Check FD Status

Shows current FD maturity amount.

 Check Loan Status

Shows outstanding loan amount and allows repayment.


---

 Data Stored in bank_info.csv

Each user record:

Index	Field	Description

0	Name	Username
1	Account Number	12-digit number
2	Balance	Current account balance
3	Loan Amount	Total loan repayable
4	FD Amount	Amount receivable after FD maturity



---

 Limitations

No password or PIN system

Basic validation for string inputs

CSV used as a simple database (not secure)

Console-based (no GUI)



---

 Future Improvements

Add password authentication

Provide account closing feature

Implement compound interest

GUI interface using Tkinter or Flask

Support multiple FDs & loans



---

 Thank You for Using Children Bank!

The program ends with:

Thank you!!
