s=input().strip("()")
if s:
  a=tuple(int(x.strip()) for x in s.split(","))
else:
  a=()
chan=tuple(x for x in s if x%2==0)
le=tuple(x for x in s if x%2!=0)
print(chan)
print(le)
