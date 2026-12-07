a, op, b = input().split()

a = float(a)
b = float(b)

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b != 0:
        print(a / b)
    else:
        print("Error")
else:
    print("Invalid operator")