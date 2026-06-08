# OOP-WEEK-assignment-
Banye Samuel chukwuebuka 
class InsufficientFundsError(Exception):
    pass


class BankAccount:
    transaction_fee = 0.30

    def __init__(self, owner, initial_balance=0.0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.owner = owner
        self.__balance = float(initial_balance)

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        total = amount + BankAccount.transaction_fee

        if total > self.__balance:
            raise InsufficientFundsError("Insufficient funds")

        self.__balance -= total

    @classmethod
    def from_dict(cls, data):
        return cls(data["owner"], data["balance"])

    def __str__(self):
        return f"Owner: {self.owner}, Balance: ₦{self.balance:.2f}"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"
