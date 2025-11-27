
balance = 2000
pin = 7676

while True:
    user_pin = int(input("Enter your PIN: "))

    if user_pin == pin:

        """
        select one and continue
        1. check balance
        2. withdraw money
        3. Deposit money
    
        """

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Your balance is", balance)

        elif choice == 2:
            amount = int(input("Enter your withdraw amount: "))
            if amount <= balance:
                balance -= amount
                print("your account balane is",balance)
                print("congrats withdraw is successfuly",amount)
            else:
                print("Not Avilable balance!")

        elif choice == 3:
            amount = int(input("Enter your deposit amount: "))
            balance += amount
            print("your Deposit successful",balance)

        else:
            print("Invalid choice")

    else:
        print("Wrong PIN")
        break    
