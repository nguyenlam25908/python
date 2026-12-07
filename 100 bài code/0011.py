giay = int(input())
gio = giay//3600
phut = (giay - gio*3600)//60
giay = giay - gio*3600 - phut*60
print(f"{gio}:{phut}:{giay}")
