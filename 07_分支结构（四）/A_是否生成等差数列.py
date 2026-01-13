a, b, c = map(int, input().split())

if c == 0:
    print("ERR")
elif (a <= b and c > 0) or (a >= b and c < 0):
    print(list(range(a, b, c)))
else:
    print("ERR")