n = int(input())
n = abs(n)
if n == 0:
    dem = 1
else:
    dem = 0
    while n > 0:
        n = n//10
        dem += 1
print(dem)
