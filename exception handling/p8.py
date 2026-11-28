#example of atm transaction
amount=int(input("Enter the amount to withdraw: "))
balance =1000

try:
    if amount<=0:
        raise ValueError("amount must be positive")
    if amount>balance:
        raise Exception("Insufficient balance")
    balance-=amount
    print("Withdrawal successful")
    print("Remaining balance:", balance)
except ValueError as e:
    print( e)
except Exception as e:
    print(e)
