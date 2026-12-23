from abc import ABC, abstractmethod
from datetime import datetime


# 1. Abstraction: Base blueprint that cannot be instantiated directly
class BankAccount(ABC):
    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0):
        self.account_number = account_number
        self.holder_name = holder_name
        # 2. Encapsulation: Private attributes to protect sensitive data
        self.__balance = initial_balance
        self.__transactions = []
        if initial_balance > 0:
            self._record_transaction("Initial Deposit", initial_balance)

    def _record_transaction(self, tx_type: str, amount: float):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__transactions.append(f"[{timestamp}] {tx_type}: ₹{amount:,.2f}")

    def get_balance(self) -> float:
        return self.__balance

    def _update_balance(self, amount: float):
        self.__balance += amount

    def deposit(self, amount: float):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self._update_balance(amount)
        self._record_transaction("Deposit", amount)
        print(f"Deposited ₹{amount:,.2f}. New Balance: ₹{self.__balance:,.2f}")

    @abstractmethod
    def withdraw(self, amount: float):
        pass

    def print_statement(self):
        print(f"\n--- Statement for {self.holder_name} ({self.account_number}) ---")
        for tx in self.__transactions:
            print(tx)
        print(f"Current Balance: ₹{self.__balance:,.2f}\n")


# 3. Inheritance & 4. Polymorphism: Child classes with specialized behavior
class SavingsAccount(BankAccount):
    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0, min_balance: float = 500.0):
        super().__init__(account_number, holder_name, initial_balance)
        self.min_balance = min_balance

    def withdraw(self, amount: float):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.get_balance() - amount < self.min_balance:
            print(f"Denied: Minimum balance of ₹{self.min_balance:,.2f} must be maintained.")
        else:
            self._update_balance(-amount)
            self._record_transaction("Withdrawal", amount)
            print(f"Withdrew ₹{amount:,.2f}. Remaining Balance: ₹{self.get_balance():,.2f}")


class CurrentAccount(BankAccount):
    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0, overdraft_limit: float = 10000.0):
        super().__init__(account_number, holder_name, initial_balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.get_balance() + self.overdraft_limit < amount:
            print("Denied: Overdraft limit exceeded.")
        else:
            self._update_balance(-amount)
            self._record_transaction("Overdraft/Withdrawal", amount)
            print(f"Withdrew ₹{amount:,.2f}. Remaining Balance: ₹{self.get_balance():,.2f}")


# --- Example Usage ---
if __name__ == "__main__":
    acc1 = SavingsAccount("SAV1001", "Neha Senthil", 5000.0)
    acc1.deposit(2500.0)
    acc1.withdraw(6800.0)  # Denied due to minimum balance rule
    acc1.withdraw(1500.0)  # Allowed
    acc1.print_statement()

    acc2 = CurrentAccount("CUR2001", "Codomax Labs", 2000.0)
    acc2.withdraw(8000.0)  # Allowed via overdraft limit
    acc2.print_statement()
