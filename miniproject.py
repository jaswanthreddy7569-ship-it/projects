# Simple custom errors
class NotEnoughMoney(Exception):
    pass

class WrongAmount(Exception):
    pass


# Bank Account class
class Bank:
    def __init__(self, name):
        self.name = name
        self.balance = 0

    def deposit(self, money):
        if money <= 0:
         raise WrongAmount("Enter money greater than 0")
        self.balance += money
        print("Money added!")

    def withdraw(self, money):
        if money <= 0:
            raise WrongAmount("Enter money greater than 0")
        if money > self.balance:
            raise NotEnoughMoney("Not enough balance")
        self.balance -= money
        print("Money taken!")

    def show_balance(self):
        print("Your balance is:", self.balance)


# Main program
name = input("Enter your name: ")
user = Bank(name)

while True:
    print("1. Add Money")
    print("2. Take Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Choose: ")

    try:
        if choice == "1":
            m = int(input("Enter money: "))
            user.deposit(m)

        elif choice == "2":
            m = int(input("Enter money: "))
            user.withdraw(m)

        elif choice == "3":
            user.show_balance()

        elif choice == "4":
            print("Thank you for visiting!")
            break

        else:
            print("Wrong choice")

    except Exception as e:
        print("Error:", e)