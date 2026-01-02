l = list(map(int, input().split()))

print("{:.2f}".format((sum(l) - max(l) - min(l)) / (len(l) - 2)))