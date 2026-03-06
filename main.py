from calculator import Calculator

calc = Calculator()

a = float(input("Enter first number: "))
op = input("Operation (+ - * /): ")
b = float(input("Enter second number: "))

if op == "+":
    print(calc.add(a, b))
elif op == "-":
    print(calc.subtract(a, b))
elif op == "*":
    print(calc.multiply(a, b))
elif op == "/":
    print(calc.divide(a, b))