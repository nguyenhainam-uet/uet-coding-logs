n=list(map(int,input().split()))
X=int(input())
dem=0
for a,b in n:
  if a+b=X:
     dem+=1
  print(dem)