class InsufficientBalance(Exception):

    pass

balance = 5000

withdraw = 7000

if withdraw > balance:

    raise InsufficientBalance("Not enough balance")

print("Transaction successful")