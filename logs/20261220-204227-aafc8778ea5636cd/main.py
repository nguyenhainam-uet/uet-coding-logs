s=""
while True:
  try:
    s+=input()+ " "
  except EOFError:
    break
nums=list(map(int,input().split()))
if len(nums)>1 and nums[0]==len(nums)-1:
  arr=nums[1:]
else:
  arr=nums
positions=[]
for i in range(len(arr)):
  if arr[i]==7:
    positions.append(i)
if positions:
  positions.sort(reverse=True)
  print(*positions)
else:
  print("Not found")