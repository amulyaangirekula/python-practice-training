import logging

logging.basicConfig(
    filename='exception.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
class Error(Exception):
    """Base class for other exceptions"""
    pass

def withdraw(balance, withdrawamount):
    try:
        logging.info(f"User attempting to withdraw {withdrawamount} from account balance {balance}")

        if balance<=0:
            logging.error(f"Invalid balance: {balance}. Balance cannot be negative or zero.")
            raise ValueError("Balance cannot be negative or zero")
        
        if withdrawamount>balance:
            logging.error(f"Insufficient funds: Attempted to withdraw {withdrawamount} with balance {balance}.")
            raise Error("Insufficient funds")
        
        logging.info(f"Withdrawing {withdrawamount} from account balance {balance}")
        balance -= withdrawamount
        logging.info(f"Withdrawal successful. New balance: {balance}")
        return f"Balance : {balance}"

    except ValueError as e:
        logging.error(f"error occurred: {e}")
        return "Invalid balance"
    
    except Error as e:
        logging.critical(f"error occurred: {e}")
        return "Insufficient funds"

print(withdraw(int(input("Enter account balance: ")), int(input("Enter withdrawal amount: "))))