def factorial(n: int) -> int:
    if n==0 or n==1:
      return 1
    else:
      giai_thua=1
      for i in range(1,n+1):
        giai_thua*=i
      return giai_thua

n = int(input())
print(factorial(n))