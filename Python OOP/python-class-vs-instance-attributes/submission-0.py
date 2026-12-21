class BankAccount: 
    # TODO: Add class and instance attributes at their appropriate places
    total_accounts = 2
    total_balance = 3000
    
    def __init__(self, name, balance) -> None:
        self.name = name
        self.balance = balance

# TODO: Create two accounts
bankAccount1 = BankAccount("Alice", 1000)
bankAccount2 = BankAccount("Bob", 2000)

# TODO: Print the information using the mentioned format
print(f"Alice's balance: ${bankAccount1.balance}")
print(f"Bob's balance: ${bankAccount2.balance}")
print(f"Total Accounts: {BankAccount.total_accounts}")
print(f"Total Balance: ${BankAccount.total_balance}")
