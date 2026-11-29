a, b, c = map(int, input().split())
max = a
if b > max :
    max = b
    print(f"{max}")
elif c > max :
    max = c
    print(f"{max}")
if a == b == c : 
    print("=")

