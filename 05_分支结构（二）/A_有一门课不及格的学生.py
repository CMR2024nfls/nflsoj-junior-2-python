a, b = map(int, input().split())
n = 0

if a < 60:
    n += 1
if b < 60:
    n += 1

print(int(n == 1))