import math
while True:
    n = int(input())
    if n > 0:
        break
songuyento = 0
if n < 2:
    songuyento += 1
else:
    for i in range(2, math.isqrt(n)+1):
        if n % i == 0:
            songuyento += 1
            break
if songuyento == 0:
    print(True)
else:
    print(False)