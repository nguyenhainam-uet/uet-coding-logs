items=input().split()
result={}
for item in items:
  key,value=n.split(':',1)
  if key not in result:
    result[key]=[]
  result[key].append(value)
print(result)