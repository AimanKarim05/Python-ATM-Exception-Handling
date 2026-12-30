# Python ATM System

A command-line ATM simulator built using Python. This project demonstrates object-oriented programming, encapsulation, exception handling, and input validation through a simple banking system.

## Features

- View account balance
- Deposit money
- Withdraw money
- Prevent overdrafts
- Reject negative and zero transaction amounts
- Handle invalid user inputs without crashing
- Interactive ATM menu

## Technologies Used

- Python 3
- Python Standard Library

## Programming Concepts

| Concept | Implementation |
|---|---|
| Object-Oriented Programming | BankAccount class and objects |
| Encapsulation | Private balance attribute |
| Properties | Controlled access using @property |
| Exception Handling | try, except and raise |
| Exception Propagation | Raising exceptions inside class methods and handling them in main() |
| Input Validation | Preventing invalid transactions |
| Control Flow | Loops and conditional statements |
| Separation of Concerns | Separating banking logic from the user interface |

## How to Run

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/python-atm-system.git
```

Navigate to the project directory:

```bash
cd python-atm-system
```

Run the program:

```bash
python atm.py
```

## Example Menu

```text
Welcome to the ATM
Account holder name: Aiman

1. Check balance
2. Deposit money
3. Withdraw money
4. Exit

Enter your choice:
```

## Error Handling

The system handles common transaction errors, including:

- Invalid numerical input
- Insufficient account balance
- Negative or zero transaction amounts
- Invalid menu selections

## Learning Objectives

This project was developed to strengthen my understanding of Python and software engineering fundamentals, with a particular focus on combining object-oriented programming with exception handling.

It serves as a stepping stone toward developing larger backend applications and database-driven management systems.

## Future Improvements

- Automated unit testing
- Multiple bank accounts
- Transaction history
- Account authentication
- SQLite database integration
- Persistent account balances

## Author

**Aiman Karim**

Developed as part of my software engineering learning journey.
