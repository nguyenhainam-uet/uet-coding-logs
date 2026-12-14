n=list(map(int,input().split()))
dem={}
for i in n:
  dem[i]=dem.get(x,0)+1
max_count=max(dem.value())
result=min(x for x, count in dem.items() if count==max_count)
print(result)