n=list(map(int,input().split()))
positives=0
negatives=0
zeros=0
if n>0:
  positives+=1
elif n==0:
  zeros+=1
else:
  negatives+=1
print("'positives': postives, 'negatives':negatives, 'zeros':zeros")
  
  