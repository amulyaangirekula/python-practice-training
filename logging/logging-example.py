import logging

logging.basicConfig(
    filename='example.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def login(username,password):
    logging.info(f"User - {username} is trying to login")

    if username!="user":
        logging.warning(f"Login failed : {username} is not a valid user")
        return "Invalid username"

    elif password!="1234":
        logging.error(f"login failed : {username} has entered wrong password")
        return "Invalid password"
    
    else:
        logging.info(f"Login successful for user - {username}")
        return "Login successful"
    
print(login("userrr","1234"))
print(login("user","12345"))
print(login("user","1234"))