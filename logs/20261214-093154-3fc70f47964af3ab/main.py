try:
  a=list(map(int,input().split()))
except EOFError:
  a=[]
try:
  b=list(map(int,input().split()))
except EOFError:
  b=[]
c=[]
for i in a:
  if i in b and i not in c:
    c.append(i)
print(c)