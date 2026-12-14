a=list(map(int,input().split()))
tong=0
for i in range(1,len(a)-1):
  if a[i]>a[i-1] and a[i]>a[i+1]:
    tong+=a[i]
print(tong)