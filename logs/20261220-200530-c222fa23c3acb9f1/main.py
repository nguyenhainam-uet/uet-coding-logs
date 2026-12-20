s=input()
s=s.replace('[','').replace(']','').replace(',',' ')
parts=s.split()
nums=[]
for x in parts:
  nums.append(int(x))
n=len(nums)
if n==0:
  print(0)
else:
  dp=[1]*n
  for i in range(n):
    for j in range(i):
      if nums[i]>nums[j]:
        if dp[j]+1>dp[i]:
          dp[i]=dp[j]+1
  ans=dp[0]
  for x in dp:
    if x>ans:
      ans=x
  print(ans)
    