

def show_balance(balance):
    print(f"Your current balance is ${balance:.2f} \n")

def deposit():
    amount = float(input("Please enter the amount to deposit : $"))
   
    if amount < 0:
       print("amount is not valid")
       return 0
    else: return amount
       
def withdraw(balance):
    amount = float(input("Please enter the amount you want to withdraw : $"))

    if amount > balance:
        print("Not a valid amount")
        return 0
    elif amount < 0:
        print("Not a valid amount")
        return 0
    else : 
        return amount

def main():
    balance = 0
    is_running = True 

    while is_running: 
        print("-----Banking System Program----- \n")
        print("1. Show Balance ")
        print("2. Deposit ")
        print("3. Withdraw")
        print("4. Quit ")

        choice = input("Please enter your choice (1-4) : ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            is_running = False
        else: 
            print("Not a valid option")

    print("Thankyou, have a nice day")


if __name__ == "__main__":
    main()
    


