y1, m1, d1 = map(int, input().split())
y2, m2, d2 = map(int, input().split())

if y1 > y2:
    print("No")
elif y1 == y2:
    if m1 > m2:
        print("No")
    elif m1 == m2:
        if d1 >= d2:
            print("No")
        else:
            print("Yes")
    else:
        print("Yes")
else:
    print("Yes")