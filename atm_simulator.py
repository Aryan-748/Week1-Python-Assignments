# Simple ATM Simulator

PIN = "1234"
balance = 5000


def check_balance():
    print(f"\nCurrent Balance: ₹{balance}")


def deposit():
    global balance
    amount = float(input("Enter amount to deposit: ₹"))

    if amount > 0:
        balance += amount
        print("Deposit Successful!")
        print("Updated Balance: ₹", balance)
    else:
        print("Invalid Amount")


def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: ₹"))

    if amount <= balance:
        balance -= amount
        print("Withdrawal Successful!")
        print("Remaining Balance: ₹", balance)
    else:
        print("Insufficient Balance")


def menu():
    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid Choice")


entered_pin = input("Enter your 4-digit PIN: ")

if entered_pin == PIN:
    print("\nLogin Successful!")
    menu()
else:
    print("Incorrect PIN. Access Denied.")