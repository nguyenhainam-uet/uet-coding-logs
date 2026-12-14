n=list(map(int,input().split()))
k=int(input())
result=[]
while k<len(n):
  result=[::k]
print(result)