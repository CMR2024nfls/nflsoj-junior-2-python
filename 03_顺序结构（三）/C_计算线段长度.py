xa, ya = map(float, input().split())
xb, yb = map(float, input().split())

print("{:.3f}".format(((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5))