a = int(input())
f1, f2 = 1, 1
pos = 2
if a==0:
  print("Nhap so nguyen duong")
elif a<1:
    print("0 0")
elif a==1:
    print("1 1")
else:
    while f1+f2<=a:
        f1, f2 = f2, f1 + f2
        pos += 1
    print(f"{f2} {pos}")


 
  