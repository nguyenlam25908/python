tong = 0
for i in range(1, 11):
    giaithua = 1
    for j in range(1, i+1):
        giaithua *= j
    tong += giaithua
print(tong)