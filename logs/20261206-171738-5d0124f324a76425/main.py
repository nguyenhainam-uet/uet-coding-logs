def is_prime_number(x:int) -> bool:
    if x<2:
      return False
    else:
      dem=0
      for i in range(2,x+1):
        if x%i==0:
          dem+=1
        return dem==2

x = int(input())
print(is_prime_number(x))