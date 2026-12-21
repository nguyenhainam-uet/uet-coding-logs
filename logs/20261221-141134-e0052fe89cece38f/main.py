def f(n):
 a,b,pos=1,1,1
 if n<1:
   return
 if n==1:
   print("1 1")
   return
 while True:
  c=a+b
  pos+=1
  if c>n:
    print(f"{b} {pos-1}")
    break
  a,b=b,c
f=int(input())


 
  