n=list(map(int,input().split()))
length=0
a=0
for i in n:
  while i>=a:
    a=i
    length+=1
print(length)
    