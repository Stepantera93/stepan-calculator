a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
op = input("Enter an operation (+ or -): ")

if op == '+':
    print("Result:", a + b)
elif op == '-':
    print("Result:", a - b)
elif op == '*':
    print("Result:", a * b)
elif op == '/':
    print("Result:", a / b)
else:
    print("Unknown operation")