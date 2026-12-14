n=input().split()
result={}
for n in items:
  key,value=n.split(':',1)
  if key not in result:
    result[key]=[]
  result[key].append(value)
print(result)