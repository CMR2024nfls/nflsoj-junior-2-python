l = list(map(int, input().split()))
l.sort()

if l[0] + 1 == l[1] and l[1] + 1 == l[2]:
    print("TRUE")
else:
    print("FALSE")