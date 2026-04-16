balance = 0

name = input("Enter your name: ")

while True:
    print("\n1. Add Money")
    print("2. Take Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        money = int(input("Enter money: "))
        if money > 0:
            balance = balance + money
            print("Money added!")
        else:
            print("Enter valid amount")

    elif choice == "2":
        money = int(input("Enter money: "))
        if money > 0:
            if money <= balance:
                balance = balance - money
                print("Money taken!")
            else:
                print("Not enough money")
        else:
            print("Enter valid amount")

    elif choice == "3":
        print("Your balance is:", balance)

    elif choice == "4":
        print("Bye", name)
        break

    else:
        print("Wrong choice")