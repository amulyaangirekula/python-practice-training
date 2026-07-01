import logging

logging.basicConfig(
    filename='logfile.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_transaction(func):
    def wrapper(self, amount):
        logging.info(f"{func.__name__} started")

        result = func(self, amount)

        logging.info(f"{func.__name__} ended")
        return result

    return wrapper

class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
        logging.info("Creating BankAccount instance for %s with balance %s", name, balance)

    @log_transaction
    def deposit(self,amount):
        self.balance+=amount
        logging.info("Deposited %s to %s's account. New balance: %s", amount, self.name, self.balance)

    @log_transaction
    def withdraw(self,amount):
        try:
            if amount > self.balance:
                raise ValueError("Insufficient funds")
            self.balance-=amount
            logging.info("Withdrew %s from %s's account. New balance: %s", amount, self.name, self.balance)
        except ValueError as e:
            logging.warning("Error occurred while withdrawing from %s's account: %s", self.name, e)

    def __str__(self):
        return f"BankAccount(name={self.name}, balance={self.balance})"
    
    def __add__(self, other):
        if isinstance(other, BankAccount):
            return self.balance + other.balance
        return NotImplemented

    def __gt__(self, other):
        return self.balance > other.balance

    def __del__(self):
        logging.info("BankAccount instance for %s is being deleted", self.name)


accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Display Account")
    print("5. Exit")
    print("6. Compare Accounts")
    print("7. Total Balance of Two Accounts")

    choice = input("Enter choice: ")
    logging.info(f"User selected option: {choice}")

    # Create Account
    if choice == "1":
        name = input("Enter name: ")
        try:
            balance = int(input("Enter initial balance: "))
            
            if name in accounts:
                print("Account already exists!")
                logging.warning(f"Duplicate account creation attempt: {name}")
            else:
                accounts[name] = BankAccount(name, balance)
                print("Account created!")
                logging.info(f"Account created for {name} with balance {balance}")

        except ValueError:
            print("Invalid balance input!")
            logging.error("Invalid balance entered during account creation")

    #  Deposit
    elif choice == "2":
        name = input("Enter account name: ")

        if name in accounts:
            try:
                amount = int(input("Enter amount to deposit: "))
                logging.info(f"Deposit requested by {name} for amount {amount}")
                accounts[name].deposit(amount)
            except ValueError:
                print("Invalid amount!")
                logging.error(f"Invalid deposit amount entered by {name}")
        else:
            print("Account not found!")
            logging.error(f"Deposit failed - account not found: {name}")

    #  Withdraw
    elif choice == "3":
        name = input("Enter account name: ")

        if name in accounts:
            try:
                amount = int(input("Enter amount to withdraw: "))
                logging.info(f"Withdraw requested by {name} for amount {amount}")
                accounts[name].withdraw(amount)
            except ValueError:
                print("Invalid amount!")
                logging.error(f"Invalid withdrawal amount entered by {name}")
        else:
            print("Account not found!")
            logging.error(f"Withdraw failed - account not found: {name}")

    #  Display
    elif choice == "4":
        name = input("Enter account name: ")

        if name in accounts:
            logging.info(f"Display requested for account: {name}")
            print(accounts[name])
        else:
            print("Account not found!")
            logging.error(f"Display failed - account not found: {name}")

    #  Exit
    elif choice == "5":
        print("Exiting...")
        logging.info("User exited the application")
        break

    #  Compare Accounts
    elif choice == "6":
        name1 = input("Enter first account name: ")
        name2 = input("Enter second account name: ")

        if name1 in accounts and name2 in accounts:
            if accounts[name1] > accounts[name2]:
                print(f"{name1} has more balance")
            else:
                print(f"{name2} has more balance")

            logging.info(f"Compared accounts {name1} and {name2}")
        else:
            print("One or both accounts not found!")
            logging.error("Comparison failed due to missing account")

    #  Total Balance of Two Accounts
    elif choice == "7":
        name1 = input("Enter first account name: ")
        name2 = input("Enter second account name: ")

        if name1 in accounts and name2 in accounts:
            total = accounts[name1] + accounts[name2]
            print(f"Total balance: {total}")

            logging.info(f"Total balance calculated for {name1} and {name2}")
        else:
            print("One or both accounts not found!")
            logging.error("Addition failed due to missing account")

    #  Invalid choice
    else:
        print("Invalid choice!")
        logging.warning(f"Invalid menu choice entered: {choice}")