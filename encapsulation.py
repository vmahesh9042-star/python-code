class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    # Display account details
    def display_details(self):
        print("Account Holder:", self.account_holder)
        print("Balance:", self.__balance)

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited:", amount)
        else:
            print("Invalid deposit amount!")

    # Check balance
    def get_balance(self):
        return self.__balance


# Creating object
account1 = BankAccount("Maheshwari", 5000)

print("\nAccount Details:")
account1.display_details()

print("\nDeposit Process:")
account1.deposit(2000)

print("Updated Balance:", account1.get_balance())
