import logging as lg
lg.basicConfig(filename="app.log",
                level=lg.DEBUG,
                format= "[%(asctime)s - %(levelname)s] -%(message)s")
#operations
operations = (
    "1. Balance Enquiry\n",
    "2. Withdrawal\n",
    "3. Deposite\n",
    "4. Transfer\n",
    "5. History\n",
    "6. Exit\n"
)

#accounts table
account_details = {458513: 2923,
                   123456:7890
                   }
#transaction_table
transection_table = {458513: [],
                     123456: []
                     }

#users_table
users_table = {458513:['Yamuna', 'Date of birth', 1000],
               123456:['Prasanth','21-06-2000',1250]
               }

#checking user login
def check_login(account_no:int, pin:int):
     #check user are present in user table
    if account_no in account_details:
        #pin validation
        if account_details[account_no]==pin:
            lg.info("User Successfully Logined")
            return True
        else:
            lg.warning("Incorrect Login Credentials")
    else:
        lg.warning("User Not Found") 
        return False 
def balance_enquiry(account_no):
    lg.debug("user in balance page")
    if account_no in users_table:
        amount = users_table[account_no][2]
        lg.info(f"{account_no} user current amount is : { amount}")
        print(f"{account_no} user current amount is : { amount}")
    else:
        lg.warning("User not Found")
        print("User not Found")


#withdraw function
def withdrawal(account_no):
    lg.debug("user in withdrawal page")
    amount = users_table[account_no][2]
    withdraw_amount = int(input("Please Enter Withdrawal Amount:"))
    if amount >=withdraw_amount:
        users_table[account_no][2] -= withdraw_amount
        lg.info(f"{withdraw_amount} withdrawal Successfull and current amount is : {users_table[account_no][2]}")
        print(f"{withdraw_amount} withdrawal Successfull and current amount is : {users_table[account_no][2]}")

    else:
        lg.info("Insufficient Amount !")
        print("Insufficient Amount !")

#deposite function
def deposite(account_no):
    lg.debug("user in deposite page !")
    deposite_amount = int(input("Please Enter the amount You want to Deposite : "))
    
    users_table[account_no][2] += deposite_amount
    lg.info(f"{deposite_amount} Deposite Successfull and current amount is : {users_table[account_no][2]}")
    print(f"{deposite_amount} Deposite Successfull and current amount is : {users_table[account_no][2]}")


#transfer function
def transfer(account_no):
    lg.debug("user in transfer page")
    transfer_account = int(input("Please Enter the transfer account number: "))
    transfer_amount = int(input("Enter the transfer amount: "))
    lg.info(f"Receiver Amount is {transfer_account} and amount is {transfer_amount}")
    current_amount = users_table[account_no][2]
    
    if transfer_account in users_table:
        if transfer_amount <= current_amount:
            #amiunt update in accounts
            users_table[account_no][2]-=transfer_amount
            users_table[transfer_account][2]+=transfer_account
           
            lg.info(f"{transfer_amount} transfer successfully and current balance is : {users_table[account_no][2]}")
            print(f"{transfer_amount} transfer successfully and current balance is : {users_table[account_no][2]}")
        else:
            lg.warning("Insufficient Amount !") 
            print("Insufficient Amount !")  
    else:
        lg.warning(f"{transfer_account} : User Not Found !") 
        print(f"{transfer_account} : User Not Found !")


#history function
def history(account_no):
    lg.debug("user in histoy page")
    print("Function Developing Under Processing !")




#exit function
def exit_fun():
    lg.debug("user in exit page")
    print("Successfully Exited from Online Banking !")
    return True


#select operation
def chose_operation(account_no:int, choice:int):
    val = False
    if choice ==1:
        balance_enquiry(account_no=account_no) 
    elif choice ==2:
        withdrawal(account_no=account_no)
    elif choice ==3:
        deposite(account_no=account_no)
    elif choice ==4:
        transfer(account_no=account_no)
    elif choice ==5:
        history(account_no=account_no)
    elif choice ==6:
        val = exit_fun()
    else:
        print("Invalid Choice Please Select Between (1-6)")
    if val:
        return val                                      
#main function
if __name__ == "__main__":
    print("Welcome to the online Codegnan Banking")
    lg.info("Welcome to the online Codegnan Banking")
    account_no = int(input("Please Enter your Account Number:"))
    pin = int(input("Please Enter Your Pin: "))
    lg.info(f"User Account Number is : {account_no} and Pin is: {pin}")
    while True:

        if check_login(account_no=account_no, pin=pin):

            print(*operations)
            lg.info(operations)
            choice = int(input("select operations(1-6):"))
            exit_fun_val= chose_operation(account_no=account_no, choice=choice)
            if exit_fun_val:
                break

        else:
            lg.warning(f"Login Credentials incorrect {account_no} and {pin}") 
            print(f"Login Credentials incorrect {account_no} and {pin}")   


