def fib(x):
  vi_tri=2
  a,b=0,1
  for _ in (a,b+1):
    a,b=b,a+b
    vi_tri+=1
    return b, vi_tri
A=int(input())
if A==0:
   print("Nhap so nguyen duong")
else:
  if x<A:
  print(x, vi_tri)
  