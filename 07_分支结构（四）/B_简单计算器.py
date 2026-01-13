a, b, c = input().split()
a = int(a)
b = int(b)

if c == '+':
    print(a + b)
elif c == '-':
    print(a - b)
elif c == '*':
    print(a * b)
elif c == '/':
    if b == 0:
        print("Divided by zero")
    else:
        print(a / b)
else:
    print("Invalid operator")