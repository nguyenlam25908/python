import math
n = int(input())
uocmax = 1
if n < 2:
    print("Không thoả mãn điều kiện")
else:
    for i in range(2, math.isqrt(n) + 1):
        if i > uocmax:
            i = uocmax
        else:
            pass
print(uocmax)
