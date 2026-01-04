import math

def calculate():
    print("Choose operation: +, -, *, /, ^ (power), sqrt, sin, cos, log")
    op = input("Operation: ").strip()
    
    if op in ['+', '-', '*', '/','^']:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        if op == '+': print(a + b)
        elif op == '-': print(a - b)
        elif op == '*': print(a * b)
        elif op == '/': print(a / b)
        elif op == '^': print(a ** b)
    elif op in ['sqrt','sin','cos','log']:
        a = float(input("Enter number: "))
        if op == 'sqrt': print(math.sqrt(a))
        elif op == 'sin': print(math.sin(math.radians(a)))
        elif op == 'cos': print(math.cos(math.radians(a)))
        elif op == 'log': print(math.log(a))
    else:
        print("Invalid operation!")

calculate()
