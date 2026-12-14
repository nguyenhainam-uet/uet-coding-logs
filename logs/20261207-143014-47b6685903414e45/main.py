items=input().split()
result={}
for item in items:
  key,value=item.split(':',1)
  if key not in result:
    result[key]=[]
  result[key].append(value)
print(result)