#Simple ATM
balance = int(input("Enter your Account Balance: "))
withdrawal = int(input("Enter Withdrawal Amount:"))

if withdrawal <= 0:
    print("An Amount Cannot be Negative or Zero!")
elif withdrawal > balance:
    print("Insufficient Balance!")
else:
    remaining = balance - withdrawal
    print("Remaining Amount:", remaining)