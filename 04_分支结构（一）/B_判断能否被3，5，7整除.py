n = int(input())
ans = ["", "3 ", "5 ", "7"]

a, b, c = 0, 0, 0

if n % 3 == 0:
    a = 1

if n % 5 == 0:
    b = 2

if n % 7 == 0:
    c = 3

print(ans[a] + ans[b] + ans[c])