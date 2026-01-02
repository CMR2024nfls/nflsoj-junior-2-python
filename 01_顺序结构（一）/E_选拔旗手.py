l = list(map(int, input().split()))
l.sort()
l.reverse()

print(int(sum(l[:5]) / 5))