nums=list(map(int,input().split()))
k=int(input())

result[]
n=len(nums)

for i in range(n):
  for j in range(i+1,n):
    if nums[i]+nums[j]==k:
      pair=(nums[i],nums[j])
      if pair not in result:
        result.append(pair)
result.sort(key=lambda x: x[0])
print(result)