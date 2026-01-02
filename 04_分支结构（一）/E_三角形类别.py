a = list(map(int, input().split()))
a.sort()

if a[0] + a[1] <= a[2]:
    print("no")
elif a[0]**2 + a[1]**2 > a[2]**2:
    print("ruijiao")
elif a[0]**2 + a[1]**2 == a[2]**2:
    print("zhijiao")
else:
    print("dunjiao")