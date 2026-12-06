def fib(n: int) -> int:
    if n==0:
      return 0
    elif n==1:
      return 1
    else:
      a,b=0,1
      for i in range(1,n+1):
        a,b=b,b+a
      return b
n = int(input())
print(fib(n))