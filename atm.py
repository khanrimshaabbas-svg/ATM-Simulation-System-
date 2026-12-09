"""
ATM Simulation System (Object-Oriented Python)
Author: Rimsha Abbas
----------------------------------------------
A simple console ATM that supports checking balance, depositing and
withdrawing money, with input validation.

Run: python atm.py
"""


class ATM:
    """
    ATM class encapsulates all banking operations.
    Features: Check balance, Deposit, and Withdraw with validation.
    """

    def __init__(self, initial_balance: float = 0.0):
        # Encapsulation: using a private-style variable for balance
        self._balance = initial_balance

    def check_balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print("❌ Deposit amount must be positive.")
            return False
        self._balance += amount
        print(f"✅ Successfully deposited: {amount}")
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print("❌ Withdrawal amount must be positive.")
            return False
        if amount > self._balance:
            print("❌ Insufficient balance.")
            return False
        self._balance -= amount
        print(f"✅ Successfully withdrawn: {amount}")
        return True


class ATMController:
    """
    ATMController class handles user interaction and the menu system.
    """

    def __init__(self, atm: ATM):
        self.atm = atm

    def display_menu(self) -> None:
        print("\n🏧 ATM Menu")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

    def run(self) -> None:
        print("🏧 Welcome to the Arch Technologies ATM System")
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                print(f"💰 Current Balance: {self.atm.check_balance()}")
            elif choice == "2":
                try:
                    amt = float(input("Enter deposit amount: "))
                    self.atm.deposit(amt)
                except ValueError:
                    print("❌ Invalid input. Please enter a number.")
            elif choice == "3":
                try:
                    amt = float(input("Enter withdrawal amount: "))
                    self.atm.withdraw(amt)
                except ValueError:
                    print("❌ Invalid input. Please enter a number.")
            elif choice == "4":
                print("👋 Thank you for using our service. Goodbye!")
                break
            else:
                print("❌ Invalid option. Please try again.")


# Entry point for the simulation
if __name__ == "__main__":
    # Starting with a default balance for testing
    my_account = ATM(initial_balance=1000.0)
    controller = ATMController(my_account)
    controller.run()
