def calculator():
    print("\n===== PYTHON CALCULATOR =====")

    while True:
        try:
            num1 = float(input("\nEnter first number: "))
            num2 = float(input("Enter second number: "))

            print("\n1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")
            print("5. Exit")

            choice = input("Choose operation: ")

            if choice == "1":
                print("Result:", num1 + num2)

            elif choice == "2":
                print("Result:", num1 - num2)

            elif choice == "3":
                print("Result:", num1 * num2)

            elif choice == "4":
                if num2 != 0:
                    print("Result:", num1 / num2)
                else:
                    print("Cannot divide by zero!")

            elif choice == "5":
                print("Thank you for using calculator!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter valid numbers!")


calculator()
