def sum_even(numbers: list) -> int:
    if numbers == False:
        return 0
    i = 0
    sum = 0
    while i < len(numbers):
        if numbers[i] % 2 == 0:
            sum += numbers[i]
        i += 1
    return sum


class BankAccount:
    """A simple bank account class."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> bool:
        """Add amount to balance if amount > 0 and return True; otherwise return False."""
        if amount > 0:
            self.balance = self.balance + amount
            return True
        return False

    def withdraw(self, amount: float) -> bool:
        """Subtract amount from balance if 0 < amount <= balance and return True; otherwise return False."""
        if 0 < amount <= self.balance:
            self.balance = self.balance - amount
            return True
        return False

    def get_balance(self) -> float:
        return self.balance
