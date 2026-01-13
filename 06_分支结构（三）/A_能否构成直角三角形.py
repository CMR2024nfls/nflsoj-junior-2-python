l = list(map(int, input().split()))
l.sort()

if l[0]**2 + l[1]**2 == l[2]**2:
    print("{:.1f}".format(l[0] * l[1] / 2))
else:
    print("No")