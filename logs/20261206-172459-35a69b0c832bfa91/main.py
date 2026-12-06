def is_perfect_number(x:int) -> bool:
  if x<=1:
    return False
  else:
    tong_uoc=0
    for i in range(1,x):
      if x%i==0:
        tong_uoc+=i
      return tong_uoc==x

x = int(input())
print(is_perfect_number(x))