class BankAccount:
    def __init__(self, account_number, holder_name, account_type, initial_balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.account_type = account_type
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"\n[{self.holder_name}] Deposited ₹{amount:.2f}. New balance: ₹{self.balance:.2f}")
        else:
            print("\nDeposit amount must be greater than zero.")

    def withdraw(self, amount):
        if amount <= 0:
            print("\nWithdrawal amount must be greater than zero.")
        elif amount > self.balance:
            print(f"\n[{self.holder_name}] Insufficient balance! Available: ₹{self.balance:.2f}")
        else:
            self.balance -= amount
            print(f"\n[{self.holder_name}] Withdrew ₹{amount:.2f}. Remaining balance: ₹{self.balance:.2f}")

    def check_balance(self):
        print(f"\n[{self.holder_name}] Current Balance: ₹{self.balance:.2f}")
        return self.balance

    def transfer(self, target_account, amount):
        if amount <= 0:
            print("\nTransfer amount must be greater than zero.")
        elif amount > self.balance:
            print(f"\nTransfer failed! [{self.holder_name}] has insufficient balance (₹{self.balance:.2f}).")
        else:
            self.balance -= amount
            target_account.balance += amount
            print(f"\nTransferred ₹{amount:.2f} from {self.holder_name} to {target_account.holder_name}.")

    def display_details(self):
        print("\nAccount Number:", self.account_number, "\nAccount Holder Name:", self.holder_name, "\nAccount Type:", self.account_type, f"\nCurrent Balance: ₹{self.balance:.2f}")


acc1 = BankAccount("ACC101", "Alex", "Savings", 15000)
acc2 = BankAccount("ACC102", "Bantu", "Current", 25000)
acc3 = BankAccount("ACC103", "Chotu", "Savings", 18000)

acc1.deposit(5000)
acc2.withdraw(3000)
acc1.check_balance()
acc2.transfer(acc3, 7000)

accounts = [acc1, acc2, acc3]
for acc in accounts:
    acc.display_details()

highest_balance_acc = max(accounts, key=lambda acc: acc.balance)

print("\nAccount with Highest Balance:")
highest_balance_acc.display_details()
