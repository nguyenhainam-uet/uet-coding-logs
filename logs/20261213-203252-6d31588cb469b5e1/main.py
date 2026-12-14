n,m=map(int,input().split())
a=list(map(int,input().split()))
ket_qua=[]
for i in range(n-m+1):
  mang_con=a[i:i+m]
  so_nho_nhat=min(mang_con)
  ket_qua.append(so_nho_nhat)
for so in ket_qua:
  print(so, end=" ")