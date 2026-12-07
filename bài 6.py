a, b, c = map(float, input().split())
if (a + b) > c or (a + c) > b or (b + c) > a:
    p =(a + b +c)/2
    dtich = (p*(p-a)*(p-b)*(p-c))**(1/2)
    print(f"{dtich:.1f}")
else:
    print("Khong phai 3 canh cua tam giac")
