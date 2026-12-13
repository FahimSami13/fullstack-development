
def atm_machine(atm_balance):
    """Handle one withdrawal and return the ATM's remaining cash."""
    withdraw_balance = float(input("Enter the amount you want to withdraw: "))
    if withdraw_balance > atm_balance:
        print("Insufficient funds. Transaction denied.")
    elif withdraw_balance <= 0:
        print("Invalid amount. Please enter a positive value.")
    elif withdraw_balance > 20000:
        print("Withdrawal limit exceeded. You can only withdraw up to 20,000.")
    elif withdraw_balance % 500 != 0:
        print("Please try again. Enter valid amount")
    else:
        atm_balance -= withdraw_balance
        print(f"Withdrawal successful. \n Total withdrawn amount: {withdraw_balance}, \n Total $1000 notes: {withdraw_balance // 1000}, \n Total $500 notes: {(withdraw_balance % 1000) // 500}")
        
    return atm_balance


attempt = 0
while attempt < 3:
    pin = input("Please enter your 4-digit PIN: ")
    if pin == "1234":
        print("Access granted.")
        # break
        atm_balance = 25000
        atm_balance = atm_machine(atm_balance)
        while True:
            choice = input("Do you want to perform another transaction? (y/n): ")
            if choice == 'y':
                atm_balance = atm_machine(atm_balance)
            elif choice == 'n':
                print("Thank you for using the ATM. Goodbye!")
                break
        break
    else:
        attempt += 1
        print(f"Incorrect PIN. You have {3 - attempt} attempts left.")
    if attempt == 3:
        print("Too many incorrect attempts. Your account has been locked.")
      

        
     
     
    
        
    
        
    