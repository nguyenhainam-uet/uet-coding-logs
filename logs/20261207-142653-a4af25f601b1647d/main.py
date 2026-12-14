n=tuple(map(int,input().split()))
k=int(input())
if len(n)>0:
  k=k%len(t)
  result=t[k:]+t[:k]
else:
  result=()
print(result)