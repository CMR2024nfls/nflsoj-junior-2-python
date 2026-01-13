n = int(input())
ans = ["No", "Yes"]

if n < 0:
    print(ans[abs(n) % 4 == 1])
elif n <= 1582:
    print(ans[n % 4 == 0])
else:
    print(ans[n % 4 == 0 and n % 100 != 0 or n % 400 == 0])