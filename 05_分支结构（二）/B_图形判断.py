s = input()

if s == 'J':
    a, b = map(int, input().split())
    print(2 * (a + b), a * b)
else:
    a, b, c = map(int, input().split())
    print(a + b + c)