n=int(input().strip())
names=[]
for _ in range(n):
  names.append(input().strip())
i=names.index("Nemo")
name1=names[(i-1)%n]
name2=names[(i+1)%n]
print(f"{name1} and {name2}")