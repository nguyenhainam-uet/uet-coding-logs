a=input().strip("()")
if a:
  s=tuple(int(x.strip())for x in a.split(","))
else:
  s=()
chan=tuple(x for x in s if x%2==0)
le=tuple(x for x in s if x%2!=0)
print(chan)
print(le)
