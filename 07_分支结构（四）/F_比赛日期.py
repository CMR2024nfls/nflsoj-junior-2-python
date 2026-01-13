m, d, y = map(int, input().split())
mon = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if y % 4 == 0 and y % 100 != 0 or y % 400 == 0:
    mon[2] = 29

if d != mon[m]:
    d = d + 1
elif m != 12:
    m = m + 1
    d = 1
else:
    y = y + 1
    m = 1
    d = 1

print("{}/{}/{}".format(m, d, y))