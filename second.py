def calworld():
    print("======== WELCOME TO CALWORLD ========")
    print("Available operations:")
    print(" +  --> Add")
    print(" -  --> Subtract")
    print(" *  --> Multiply")
    print(" /  --> Divide")
    print("=====================================")

    try:
        num1 = float(input("Enter the first number (a): "))
        num2 = float(input("Enter the second number (b): "))
        opr = input("Enter the operator (+, -, *, /): ")

        if opr == "+":
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")

        elif opr == "-":
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")

        elif opr == "*":
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")

        elif opr == "/":
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")

        else:
            print("Invalid operation. Please use +, -, *, or /.")

    except ValueError:
        print("Invalid input. Please enter numeric values only.")

calworld()
