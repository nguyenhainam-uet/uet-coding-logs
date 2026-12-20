s=""
while True:
  try:
    s+=input()+" "
  except EOFError:
    break 
part1, part2 = s.split("]] [")
intervals=eval(part1 + "]]")
queries=eval("[" + part2)
ds=[]
for l,r in intervals:
  ds.append([r-l+1,l,r])
ds.sort()
res=[]
for q in queries:
  ans=-1
  for length,l,r in ds:
    if l<=q<=r:
      ans=length
      break
  res.append(ans)
print(res)