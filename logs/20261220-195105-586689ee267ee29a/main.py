data=[]
while True:
  try:
    line=input().split()
    for num in line:
      data.append(int(num))
  except EOFError:
    break
arr=data[:-1]
X=data[-1]
dem=0
n=len(arr)
for i in range(n):
  for j in range(i):
    if arr[i]+arr[j]==X:
      dem+=1
print(dem)