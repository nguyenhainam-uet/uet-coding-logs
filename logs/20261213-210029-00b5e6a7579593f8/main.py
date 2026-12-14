n=int(input())
side=input().strip()
if side=="L":
  k=(n+1)//2
  so_nha=2*k-1+2*((k+5)//12)
else:
  k=n//2
  so_nha=2*k+2*((k-1)//12)
print(so_nha)