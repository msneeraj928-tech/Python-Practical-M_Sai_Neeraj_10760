# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 3 - Object-Oriented Programming in Python
# Question Number: 3.1 - Multi-Account Banking Application

from datetime import datetime


class InsufficientFundsError(Exception):
    """Raised when a withdrawal or transfer would overdraw the account."""


class BankAccount:
    # Class variables shared by all accounts
    total_accounts = 0
    interest_rate = 4.0  # % per annum

    def __init__(self, holder_name, account_number, opening_balance=0.0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 10 digits.")
        self.holder_name = holder_name
        self._account_number = account_number  # protected attribute
        self.__balance = 0.0                   # private attribute
        self.transactions = []                 # transaction history
        BankAccount.total_accounts += 1
        if opening_balance > 0:
            self.deposit(opening_balance, note="Opening balance")

    # ----- read-only access to protected / private data -----
    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    # ----- helpers -----
    def _record(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%d-%b-%Y %H:%M:%S")
        self.transactions.append((stamp, kind, amount, self.__balance, note))

    # ----- core operations -----
    def deposit(self, amount, note="Deposit"):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._record("CREDIT", amount, note)

    def withdraw(self, amount, note="Withdrawal"):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:  # overdraft protection
            raise InsufficientFundsError(
                f"Insufficient funds: balance is Rs. {self.__balance:,.2f}, requested Rs. {amount:,.2f}."
            )
        self.__balance -= amount
        self._record("DEBIT", amount, note)

    def transfer(self, target, amount):
        if target is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount, note=f"Transfer to {target.account_number}")
        target.deposit(amount, note=f"Transfer from {self.account_number}")

    def add_monthly_interest(self):
        interest = round(self.__balance * BankAccount.interest_rate / 1200, 2)
        if interest > 0:
            self.__balance += interest
            self._record("INTEREST", interest, f"Monthly interest @ {BankAccount.interest_rate}% p.a.")
        return interest

    def print_statement(self):
        print(f"\nStatement for {self.holder_name} ({self.account_number})")
        print(f"{'Date/Time':<22}{'Type':<10}{'Amount':>12}{'Balance':>14}  Note")
        print("-" * 78)
        for stamp, kind, amount, balance, note in self.transactions:
            print(f"{stamp:<22}{kind:<10}{amount:>12,.2f}{balance:>14,.2f}  {note}")
        print("-" * 78)
        print(f"Current balance: Rs. {self.__balance:,.2f}")

    # ----- class-level behaviour -----
    @classmethod
    def set_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10

    def __str__(self):
        return f"{self.account_number} | {self.holder_name:<15} | Rs. {self.__balance:>12,.2f}"


# ------------------------- CLI helpers -------------------------
def read_amount(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("  Please enter a valid number.")
            continue
        if value <= 0:
            print("  Amount must be greater than zero.")
            continue
        return value


def pick_account(accounts, prompt):
    number = input(prompt).strip()
    account = accounts.get(number)
    if account is None:
        print(f"  No account found with number '{number}'.")
    return account


def create_account(accounts):
    name = input("Account holder name: ").strip()
    if not name:
        print("  Name cannot be empty.")
        return
    number = input("New account number (10 digits): ").strip()
    if not BankAccount.is_valid_account_number(number):
        print("  Invalid account number. It must be exactly 10 digits.")
        return
    if number in accounts:
        print("  That account number already exists.")
        return
    try:
        opening = float(input("Opening balance (0 for none): ").strip() or 0)
        if opening < 0:
            raise ValueError
    except ValueError:
        print("  Opening balance must be a non-negative number.")
        return
    accounts[number] = BankAccount(name, number, opening)
    print(f"  Account created for {name}.")


def main():
    accounts = {}
    print("=== Multi-Account Banking Application ===")
    while True:
        print("\nMENU")
        print(" 1. Create account")
        print(" 2. Deposit")
        print(" 3. Withdraw")
        print(" 4. Transfer between accounts")
        print(" 5. Check balance")
        print(" 6. Transaction statement")
        print(" 7. Apply monthly interest")
        print(" 8. Update bank interest rate")
        print(" 9. List all accounts")
        print(" 0. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "0":
                print("Thank you for banking with us!")
                break
            elif choice == "1":
                create_account(accounts)
            elif choice in ("2", "3", "5", "6", "7"):
                account = pick_account(accounts, "Account number: ")
                if account is None:
                    continue
                if choice == "2":
                    account.deposit(read_amount("Deposit amount: "))
                    print(f"  Deposited. New balance: Rs. {account.balance:,.2f}")
                elif choice == "3":
                    account.withdraw(read_amount("Withdrawal amount: "))
                    print(f"  Withdrawn. New balance: Rs. {account.balance:,.2f}")
                elif choice == "5":
                    print(f"  Balance: Rs. {account.balance:,.2f}")
                elif choice == "6":
                    account.print_statement()
                elif choice == "7":
                    interest = account.add_monthly_interest()
                    print(f"  Interest credited: Rs. {interest:,.2f}. New balance: Rs. {account.balance:,.2f}")
            elif choice == "4":
                source = pick_account(accounts, "From account number: ")
                if source is None:
                    continue
                target = pick_account(accounts, "To account number  : ")
                if target is None:
                    continue
                source.transfer(target, read_amount("Transfer amount: "))
                print("  Transfer successful.")
            elif choice == "8":
                print(f"  Current rate: {BankAccount.interest_rate}% p.a.")
                BankAccount.set_interest_rate(float(input("New rate (%): ").strip()))
                print(f"  Interest rate updated to {BankAccount.interest_rate}% p.a.")
            elif choice == "9":
                if not accounts:
                    print("  No accounts yet.")
                else:
                    print(f"\nTotal accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}% p.a.")
                    for account in accounts.values():
                        print("  " + str(account))
            else:
                print("  Invalid choice. Please try again.")
        except (InsufficientFundsError, ValueError) as error:
            print(f"  Error: {error}")


if __name__ == "__main__":
    main()
