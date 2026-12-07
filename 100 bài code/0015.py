a, b, c = map(int,input().split())
if a > 0 and b > 0 and c > 0 and (a+b) > c and (a+c) > b and (b+c) > a:
    print("Day la 3 canh cua mot tam giac")
    cv = a + b + c
    p = cv/2
    dt = (p*(p-a)*(p-b)*(p-c))**(1/2)
    print(f"{cv:.2f} {dt:.1f}")
else :
    print("Day khong phai la 3 canh cua mot tam giac")
    