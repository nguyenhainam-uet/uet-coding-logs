n=list(map(int,input().split()))
X=int(input())
result=[]
for a,b in n:
  if a+b=X:
     result.append((a,b))
  print(result)