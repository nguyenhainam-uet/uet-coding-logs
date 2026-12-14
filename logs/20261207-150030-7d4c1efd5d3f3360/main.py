n=list(map(int,input().split()))
dem={}
for i in n:
  dem[i]=dem.get(i,0)+1
max_count=max(dem.values())
result=min(i for i, count in dem.items() if count==max_count)
print(result)