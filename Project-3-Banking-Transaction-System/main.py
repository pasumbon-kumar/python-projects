"""A command-line banking practice project with an in-memory balance."""


class BankAccount:
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Starting balance cannot be negative.")
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount


def main():
    account = BankAccount(5000)
    print("Banking Transaction System (demo)")

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Check balance\n4. Exit")
        try:
            choice = input("Choose an option: ").strip()
            if choice == "4":
                print("Goodbye!")
                break
            if choice == "3":
                print("Balance:", account.balance)
                continue
            if choice not in ("1", "2"):
                print("Choose a number from 1 to 4.")
                continue

            try:
                amount = int(input("Amount (whole rupees): "))
            except ValueError:
                print("Enter a whole number for the amount.")
                continue

            try:
                if choice == "1":
                    account.deposit(amount)
                else:
                    account.withdraw(amount)
            except ValueError as error:
                print("Transaction failed:", error)
            else:
                print("Balance:", account.balance)
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
