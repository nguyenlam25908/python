c = input()
if 'A' <= c <= 'Z':
    print(chr(ord(c)+32))
elif 'a' <= c <= 'z':
    print(chr(ord(c)-32))