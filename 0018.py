thang, nam = map(int, input().split())
A = [1,3,5,7,8,10,12]
B = [4,6,9,11]
if thang in A:
    print(31)
elif thang in B:
    print(30)
if nam%400 == 0 or (nam%4 == 0 and nam%100 != 0):
    if thang == 2:
        print(29)
else :
    if thang == 2:
        print(28)

