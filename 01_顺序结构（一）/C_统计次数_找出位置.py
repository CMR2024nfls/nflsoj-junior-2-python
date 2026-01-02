l = list(map(int, input().split(",")))

print(l.count(min(l)), l.index(max(l)) + 1)