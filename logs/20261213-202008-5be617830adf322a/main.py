a,b=list(map(int,input().split()))
n=int(input())
tong=0
dem=0
for i in range(a,b+1):
  if n%i==0:
    dem+=1
    if dem==2:
      tong+=n
  else:
    print(0)
print(tong)