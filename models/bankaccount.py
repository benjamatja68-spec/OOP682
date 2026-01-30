class BankAccount:
    
    def __init__(self, balance):
        self.balance = balance
    
    def __add__(self, other):
        if isinstance(other, BankAccount):
            new_balance = self.balance - other.balance
            new_balance = BankAccount(new_balance)
            return new_account
        return None
    
    def __add__(self, other):
        if isinstance(other, BankAccount):
            new_balance = self.balance + other.balance
            new_balance = BankAccount(new_balance)
            return new_account
        return None