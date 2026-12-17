def convert(n):
    """Agar float number poora number hai (jaise 7.0) to int (7) wapas deta hai,
    warna number jaisa hai waisa hi wapas deta hai."""
    if n.is_integer():
        return int(n)
    return n


print("----------Simple Calculator----------")
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    op = input("Enter operator (+, -, *, /): ").strip()

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        result = num1 / num2
    else:
        result = None
        print("Invalid operator, please use +, -, *, /")

    if result is not None:
        print(f"Equation : {convert(num1)} {op} {convert(num2)}")
        print(f"Result : {convert(result)}")

except ZeroDivisionError:
    print("Division by zero is not defined")
except ValueError:
    print("Invalid input 😔, please enter valid input 🙏")