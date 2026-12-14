def snt(n):
  if n<2:
    return False
  dem=0
  for i in range(2,n+1):
    if n%i==0:
      dem+=1
      if dem==2:
        return True
    else:
      return False
a,b=map(int,input().split())
tong=0
for i in range(a,b+1):
  if snt(i):
    tong+=i
print(tong)