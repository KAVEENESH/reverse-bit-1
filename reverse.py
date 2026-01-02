a = int(input("Enter decimal number: "))
b = ""
c = a
if c == 0:
    b = "0"
else:
    while c > 0:
        b = str(c % 2) + b
        c //= 2
print("Binary before:", b)
d = ""
for i in b:
    if i == '0':
        d += '1'
    else:
        d += '0'
print("Binary after :", d)
e = 0
f = len(d) - 1

for bit in d:
    e += int(bit) * (2 ** f)
    f -= 1

print("Decimal:", e)
