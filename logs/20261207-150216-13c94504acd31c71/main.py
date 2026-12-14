data=input().split()
d={}
for i in range(0,len(data),2):
  d[data[i]]=data[i+1]
reversed_d={v: k for k,v in d.items()}
print(reversed_d)