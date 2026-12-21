n=list(map(int,input().split()))
day=[]
a=day[0]
for i in n:
  if (a//10)>=(day[i]//10):
    if a>day[i]:
      a=day[i]
      day.append(a)
    
  