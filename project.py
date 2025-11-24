import random
import csv

print("{For using this banking code} \nUse this demo account details\n\nUsername:kartavya\nAccount number:715394129614\nCurrent Balance ₹10000\nOr create you can a new account\n(NOTE:If 'sign in' is not working then go for 'create new account')")
print("-----------------------------------------------------------------------------------------------------------------------------------")
print("       WELCOME TO CHILDREN BANK")

ask = input("(Choose 1 or 2) 1. Sign in to existing account\n                2. Create a new account\n               :")

if ask == "2":
    while True:
        name = input("Enter your name:")
        if len(name) > 0:
            break
        else:
            print("Enter valid name")
            continue

    while True:
        address = input("Enter your address:")
        if len(address) >= 5:
            break
        else:
            print("Enter valid address")
            continue

    while True:
        month = int(input("Enter your month of birth (in digits):"))
        if 1 <= month <= 12:
            break
        else:
            print("Invalid month")
            continue            

    while True:
        date = int(input("Enter your date of birth (in digits):"))
        if 1 <= date <= 31:
            break
        else:
            print("Invalid date")
            continue

    while True:
        year = int(input("Enter your year of birth (20XX syntax):"))
        if year <= 2007:
            break
        else:
            print("You are minor")
            continue

    while True:
        aadhar = int(input("Enter your 12 digit Aadhaar number:"))
        if 100000000000 < aadhar < 999999999999:
           break
        else:
            print("Invalid Aadhaar number")
            continue

    while True:
        pan = (input("Enter your 10 digit PAN card number:"))
        if len(pan) == 10:
            break
        else:
            print("Invalid PAN number")
            continue

    while True:
        phone = int(input("Enter your 10 digit Phone number:"))
        if 1000000000 < phone < 9999999999:
            break
        else:
            print("Invalid phone number")
            continue

    email = input("Enter your Email ID:")
    print("Please pay minimum ₹500 for creating an account")

    while True:
        amount = float(input("Pay your amount :"))
        if amount < 500:
           print("Payment failed\nMinimum amount is ₹500\n(repay)")
           continue
        else:
           print("Payment received\n")
           break

    account_number = random.randint(10**11, (10**12)-1)
    print("THANK YOU FOR CHOOSING OUR BANK\n\nHere is your account number:",account_number)
    print("Please make sure to remember this Account number")

    new_account = [name, account_number, amount, 0, 0]

    with open("bank_info.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(new_account)

elif ask == "1":
    # ----- FIXED CSV READING -----
    with open("bank_info.csv", "r") as file:
        reader = csv.reader(file)
        usernames = [row[0] for row in reader]  # Read ALL usernames

    while True:
        name = input("Enter your username*: ")
        if name in usernames:
            break
        else:
            print("Invalid username")
            continue

    with open("bank_info.csv", "r") as file:
        reader = csv.reader(file)
        for line_number, row in enumerate(reader, start=1):
            if name in row:
                v = line_number

    with open('bank_info.csv','r') as file:
        reader = csv.reader(file)
        rows = list(reader)
        x = (rows[v-1][1])

    while True:
        account_number = int(input("Enter 12 digit account number*:"))
        if account_number == int(x):
            break
        else:
            print("Invalid account number")
            continue

print(name)
print(account_number)

m = input("What do you want to do?\n          1.Debit.\n          2.Credit.\n          3.Fixed Deposit.\n          4.Apply for loan.\n          5.Check my Account balance.\n          6.Check FD status.\n          7.Check loan status.\n          8.Exit\n          :")

with open("bank_info.csv", "r") as file:
        reader = csv.reader(file)
        for line_number, row in enumerate(reader, start=1):
            if name in row:
                u = line_number
        with open('bank_info.csv','r') as file:
            reader = csv.reader(file)
            rows = list(reader)
            t = (rows[u-1][2])
            o = float(t)

if m == "5":
    print("Current balance is: ₹", o)

elif m == "1":
    while True:
        e = float(input("Enter the amount to be debited: ₹"))
        if e < float(o):
            print("Your amount is debited successfully.")
            o = o - e

            with open('bank_info.csv', 'r') as file:
                reader = csv.reader(file)
                rows = list(reader)

            for row in rows:
                if row[0] == name:
                    row[2] = o
                    break           

            with open("bank_info.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(rows)

            break
        else:
            print("Your account doesn't have sufficient balance:\n(Transaction failed)")
            continue

elif m == "2":
    e = float(input("Enter the amount to be credited: ₹"))
    print("Your amount is credited successfully.")
    o = o + e

    with open('bank_info.csv', 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)

    for row in rows:
        if row[0] == name:
             row[2] = o      
             break           

    with open("bank_info.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

elif m == "3":
    print("Our bank provides only Simple Interest on FD\n(terms and conditions are given below)")
    print("1.Minimum amount for FD is ₹5 lakhs\n2.You cannot close your account during FD period\n3.You can create only one FD for an account.") 

    g = input("Choose your FD plan.\n  Time Period        Interest\n1) 1 year            7%\n2) 2 year            7.2%\n3) 3 year            7.3%\n4) 5 year            7.5%\n:")

    if g == "1":
        while True:
            p = float(input("Enter your principal amount: ₹"))
            if p >= 500000:
                break
            else:
                print("Minimum amount should be ₹5 lakh\n(payment failed)")
                continue

        i = (p*7*1)/100
        f = p+i

        with open('bank_info.csv', 'r') as file:
            reader = csv.reader(file)
            rows = list(reader)

        for row in rows:
            if row[0] == name:
                row[4] = f
                break           

        with open("bank_info.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    elif g == "2":
        while True:
            p = float(input("Enter your principal amount: ₹"))
            if p >= 500000:
                break
            else:
                print("Minimum amount should be ₹5 lakh\n(payment failed)")
                continue

        i = (p*7.2*2)/100
        f = p+i

        with open('bank_info.csv', 'r') as file:
            reader = csv.reader(file)
            rows = list(reader)

        for row in rows:
            if row[0] == name:
                row[4] = f
                break           

        with open("bank_info.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    elif g == "3":
        while True:
            p = float(input("Enter your principal amount: ₹"))
            if p >= 500000:
                break
            else:
                print("Minimum amount should be ₹5 lakh\n(payment failed)")
                continue

        i = (p*7.3*3)/100
        f = p+i

        with open('bank_info.csv', 'r') as file:
            reader = csv.reader(file)
            rows = list(reader)

        for row in rows:
            if row[0] == name:
                row[4] = f
                break           

        with open("bank_info.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

    else:
        while True:
            p = float(input("Enter your principal amount: ₹"))
            if p >= 500000:
                break
            else:
                print("Minimum amount should be ₹5 lakh\n(payment failed)")
                continue

        i = (p*7.5*5)/100
        f = p+i

        with open('bank_info.csv', 'r') as file:
            reader = csv.reader(file)
            rows = list(reader)

        for row in rows:
            if row[0] == name:
                row[4] = f
                break           

        with open("bank_info.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

elif m == "4":
    print("Our bank only provides one type of loan (personal loan)\nWith Interest of 8.7%")
    t = float(input("Enter in how many years you will pay the amount of loan with interest (in digits):"))
    print("\nNOTE:If you do not return your amount on time, you will be Bankrupt")
    print("You can apply only for amount under ₹50 lakh")

    while True:
        l = float(input("Enter loan amount you are applying for: ₹"))
        if 0 < l <= 5000000:
            break
        else :
            print("Application rejected")
            continue

    i = (l*8.7*t)/100
    a = l+i

    print("After", t ,"years you have to pay amount of: ₹",a)

    with open('bank_info.csv', 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)

    for row in rows:
        if row[0] == name:
            row[3] = a
            break           

    with open("bank_info.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

elif m == "6":
    print("Your FD is safe")
    with open("bank_info.csv", "r") as file:
        reader = csv.reader(file)
        for line_number, row in enumerate(reader, start=1):
            if name in row:
                u = line_number
        with open('bank_info.csv','r') as file:
            reader = csv.reader(file)
            rows = list(reader)
            t = (rows[u-1][4])

    print("Your FD amount is: ₹",t)

elif m == "7":
    with open("bank_info.csv", "r") as file:
        reader = csv.reader(file)
        for line_number, row in enumerate(reader, start=1):
            if name in row:
                u = line_number

        with open('bank_info.csv','r') as file:
            reader = csv.reader(file)
            rows = list(reader)
            t = (rows[u-1][3])
            o = float(t)

    print("Your current loan amount is: ₹",t)

    if o != 0:
        r = input("Do you want to pay this amount?\n(NOTE:you have to pay entire amount at once.)\n1.Yes\n2.No\n:")

        if r == "1":
            while True:
                w = float(input("Enter the amount to pay: ₹"))
                if w == o:
                    print("Payment received")

                    with open('bank_info.csv', 'r') as file:
                        reader = csv.reader(file)
                        rows = list(reader)

                    for row in rows:
                        if row[0] == name:
                            row[3] = 0
                            break           

                    with open("bank_info.csv", "w", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerows(rows)
                    break
                else:
                    print("(Payment failed)\nPay exact amount.")
                    continue
        else:
            print("Hope you will pay it on time")

print("Thank you!!")
