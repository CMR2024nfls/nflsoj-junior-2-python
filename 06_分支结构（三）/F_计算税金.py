n = float(input())

if n >= 10000:
    print("Tax={:.2f}yuan".format(n * 0.05))
elif n >= 5000:
    print("Tax={:.2f}yuan".format(n * 0.03))
elif n >= 1000:
    print("Tax={:.2f}yuan".format(n * 0.02))
else:
    print("Tax=0.00yuan")