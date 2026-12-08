import math
a, b = map(int, input().split())
tong = 0
for i in range(a, b + 1):
    if i < 2:
        continue
    else:
        for j in range(2, math.isqrt(i) + 1):
            if i%j == 0:
                break
        else:
                tong += i
print(tong)
