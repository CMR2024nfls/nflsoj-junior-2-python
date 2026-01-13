a = float(input())
h1, m1, s1 = map(int, input().split(":"))
h2, m2, s2 = map(int, input().split(":"))

t = (h2 - h1) * 3600 + (m2 - m1) * 60 + s2 - s1

if t <= 900:
    print("一路平安")
elif t % 900 == 0:
    print("{:.2f}".format(t // 900 * a - a))
else:
    print("{:.2f}".format(t // 900 * a))