# Python OOP Banking System

A modular banking application built using core Object-Oriented Programming principles in Python.

## Class Architecture Diagram

```mermaid
classDiagram
    class BankAccount {
        <<abstract>>
        +str account_number
        +str holder_name
        -float __balance
        -list __transactions
        +get_balance() float
        +deposit(amount: float)
        +withdraw(amount: float)*
        +print_statement()
    }

    class SavingsAccount {
        +float min_balance
        +withdraw(amount: float)
    }

    class CurrentAccount {
        +float overdraft_limit
        +withdraw(amount: float)
    }

    BankAccount <|-- SavingsAccount : inherits
    BankAccount <|-- CurrentAccount : inherits
```

## OOP Principles Applied
- **Abstraction:** `BankAccount` uses Python's `abc` module to enforce a standard `withdraw()` interface across all account types.
- **Encapsulation:** Account balance (`__balance`) and transaction logs (`__transactions`) are private and modified only through validated methods.
- **Inheritance:** `SavingsAccount` and `CurrentAccount` inherit common attributes and deposit/statement logic from `BankAccount`.
- **Polymorphism:** Both child classes override `withdraw()` to apply distinct rules (minimum balance vs. overdraft protection).

