n=int(input())
a=list(map(int,input().split()))
pos=[]
for i in range(n-1,-1,-1):
  if a[i]==7:
    pos.append(i)
if len(pos)==0:
  print("Not found")
else:
  print(*pos)