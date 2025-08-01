def calculator():
    print("=== Basic Calculator ===")
    
    # Get first number
    try:
        num1 = float(input("Enter the first number: "))
    except ValueError:
        print("Invalid input! Please enter a valid number.")
        return
    
    # Get second number
    try:
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! Please enter a valid number.")
        return
    
    # Get operation
    operation = input("Enter operation (+, -, *, /): ").strip()
    
    # Perform calculation based on operation
    if operation == '+':
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operation == '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif operation == '*':
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")s
    elif operation == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed!")
        else:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
    else:
        print("Invalid operation! Please use +, -, *, or /")

# Run the calculator
if __name__ == "__main__":
    calculator()
