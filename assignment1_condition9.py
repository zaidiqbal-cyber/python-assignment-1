a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /, %): ")

if op not in ("+", "-", "*", "/", "%"):
    print("Error: Invalid operator")
elif op in ("/", "%") and b == 0:
    print("Error: Cannot divide by zero")
elif op == "+":
    print("Result:", a + b)
elif op == "-":
    print("Result:", a - b)
elif op == "*":
    print("Result:", a * b)
elif op == "/":
    print("Result:", a / b)
else:
    print("Result:", a % b)