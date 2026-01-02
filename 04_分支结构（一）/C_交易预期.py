p, q, m = map(int, input().split())
ans = ["No", "Yes"]

print (ans[p <= m and m <= q])