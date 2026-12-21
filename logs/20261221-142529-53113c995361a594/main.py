def classifyNumber(n):
    return sum(i for i in range(1,n) if n%i==0)

n = int(input())
tong=classifyNumber(n)
if tong==n:
  print(0)
elif tong<n:
  print(-1)
else:
  print(1)

