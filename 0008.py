a, b, c = map(int, input().split())
p = (a + b + c)/2
dt = (p*(p - a)*(p - b)*(p - c))**(1/2)
bk = (a*b*c)/(4*dt)
print(p, dt)
print(f"{bk:.3f}")