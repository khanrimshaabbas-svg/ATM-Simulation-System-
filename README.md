# ATM System (Python OOP)

A console-based ATM simulation written in Python using **Object-Oriented Programming**.
It lets a user check their balance, deposit money and withdraw money, with input validation.

## Features
- Check balance
- Deposit money (amount must be positive)
- Withdraw money (amount must be positive and not more than the balance)
- Handles invalid menu choices and non-numeric input without crashing
- Clean OOP design: `ATM` (banking logic) and `ATMController` (menu and user interaction)

## OOP concepts used
- **Encapsulation:** the balance is stored in a private-style attribute (`_balance`)
- **Separation of concerns:** business logic (`ATM`) is separate from the user interface (`ATMController`)

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/ATM-System-Python.git
cd ATM-System-Python
```

No external libraries are needed, only Python 3.6 or higher.

## Usage

```bash
python atm.py
```

## Sample run

```
🏧 Welcome to the Arch Technologies ATM System

🏧 ATM Menu
1. Check Balance
2. Deposit
3. Withdraw
4. Exit
Enter your choice (1-4): 1
💰 Current Balance: 1000.0

Enter your choice (1-4): 2
Enter deposit amount: 500
✅ Successfully deposited: 500.0

Enter your choice (1-4): 3
Enter withdrawal amount: 300
✅ Successfully withdrawn: 300.0

Enter your choice (1-4): 4
👋 Thank you for using our service. Goodbye!
```

## Project structure
```
ATM-System-Python/
├── atm.py
├── README.md
├── LICENSE
└── .gitignore
```

## Tech stack
Python 3 (standard library only)

## Author
Rimsha Abbas

## License
MIT License - see the [LICENSE](LICENSE) file.
