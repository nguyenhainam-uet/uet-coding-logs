n=tuple(map(int,input().split()))
k=int(input())
if len(n)>0:
  k=k%len(t)
  result=n[k:]+n[:k]
else:
  result=()
print(result)