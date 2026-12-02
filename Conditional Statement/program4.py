#ATM withdrawal check: sufficient balance or not.
balance = float(input("Enter your account balance: "))
amount = float(input("Enter the withdrawal amount: "))
if amount <= balance:
    print("Withdrawal approved.")
else:
    print("Insufficient balance.")