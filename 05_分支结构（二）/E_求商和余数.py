a, b = map(int, input().split())

if b == 0:
    print("ERR")
else:
    print(a // b, a % b)