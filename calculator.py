from operations import add, subtract, multiply, divide


def calculator():
    print("="*50)
    print(" " * 15 + "SIMULATED CALCULATOR")
    print("="*50)

    numbers = []
    operations_list = []

    while True:
        try:
            num = float(input("Enter number: "))
            numbers.append(num)
            break
        except ValueError:
            print("Error: please enter a valid number.")

    while True:
        print("-"*50)
        op = input("Enter operation (+, -, *, /) or = to calculate: ").strip()

        if op == "=":
            result = numbers[0]
            for i, oper in enumerate(operations_list):
                next_num = numbers[i + 1]
                if oper == "+":
                    result = add(result, next_num)
                elif oper == "-":
                    result = subtract(result, next_num)
                elif oper == "*":
                    result = multiply(result, next_num)
                elif oper == "/":
                    result = divide(result, next_num)
            print("="*50)
            print(f"FINAL RESULT: {result}")
            print("="*50)
            print("Calculator closed.")
            return

        if op not in ["+", "-", "*", "/"]:
            print("Invalid operation. Please enter +, -, *, / or =.")
            continue

        operations_list.append(op)

        while True:
            try:
                num = float(input("Enter next number: "))
                numbers.append(num)
                break
            except ValueError:
                print("Error: please enter a valid number.")
