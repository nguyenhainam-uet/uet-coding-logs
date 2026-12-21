def classifyNumber(n):
  if n>0:
    S=0
    for i in range(1,n):
      if n%i==0:
         S+=i
    if S==n:
      print(0)
    elif S<n:
      print(-1)
    else:
      print(1)
  else:
    print(None)

n = int(input())
classifyNumber(n)