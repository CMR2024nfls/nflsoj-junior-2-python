a = int(input())

if a <= 10:
    print("2.50")
else:
    print("{:.2f}".format((a - 10) * 1.5 + 2.5))