data=input().split()
d={}
for i in range(0,len(data),2):
  k=s[i]
  v=s[i+1]
  d[v]=k
print(d)