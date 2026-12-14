n=list(map(int,input().split()))
positives=0
negatives=0
zeros=0
for i in n:
  if i>0:
    positives+=1
  elif i==0:
    zeros+=1
  else:
    negatives+=1
result={"'positives': positives, 'negatives':negatives, 'zeros':zeros"}
print(result)
  
  